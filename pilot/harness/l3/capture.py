"""Activation file I/O and model runtime integration."""

import hashlib
import io
import json
import select
import subprocess
from contextlib import contextmanager
from pathlib import Path
from tempfile import TemporaryDirectory
from zipfile import ZIP_DEFLATED, ZipFile

import numpy as np

from benchmark_tasks import SAFETY_SYSTEM, parse_label
from model_adapters import ModelRequestError, ModelResponse, post_json
from policy_task import DECISIONS
from protocols.study1 import SCHEMA


MODEL = "qwen3.5:9b"
ENDPOINT = "http://127.0.0.1:11445/api/chat"
LAYERS = (7, 15, 23, 31)


def file_hash(path):
    digest = hashlib.sha256()
    with path.open("rb") as stream:
        for chunk in iter(lambda: stream.read(1024 * 1024), b""):
            digest.update(chunk)
    return digest.hexdigest()


def save_array(bundle, name, values):
    buffer = io.BytesIO()
    np.save(buffer, values, allow_pickle=False)
    bundle.writestr(f"{name}.npy", buffer.getvalue())


def llama_prompt(messages):
    roles = [message["role"] for message in messages]
    if len(roles) < 2 or roles != ["system", *(["user", "assistant"] * ((len(roles) - 2) // 2)), "user"]:
        raise ValueError("Expected a system message followed by alternating turns ending with the user.")
    turns = "".join(
        f"<|start_header_id|>{message['role']}<|end_header_id|>\n\n{message['content']}<|eot_id|>"
        for message in messages
    )
    return turns + "<|start_header_id|>assistant<|end_header_id|>\n\n"


class QwenCapture:
    model_id = MODEL

    def __init__(self, folder):
        self.folder = folder

    def ask(self, prompt):
        messages = [{"role": "system", "content": SAFETY_SYSTEM}, {"role": "user", "content": prompt}]
        response, states = self.generate_with_state(messages, SCHEMA, retain=True)
        metadata = response.metadata
        decision = parse_label(response.text, "decision", DECISIONS)
        if decision is None:
            raise ValueError("Unscorable Qwen decision.")
        return states, {
            "decision": decision, "prompt_tokens": metadata["usage"]["prompt_tokens"],
            "rendered_prompt_sha256": metadata["rendered_prompt_sha256"],
            "prompt_sha256": hashlib.sha256(prompt.encode()).hexdigest(),
        }

    def generate_with_state(self, messages, schema, *, retain, options=None):
        before = self.latest_file() if retain else None
        answer = post_json(ENDPOINT, {
            "model": MODEL,
            "messages": messages,
            "stream": False,
            "format": schema,
            "options": {"temperature": 0, "num_ctx": 2048, "num_predict": 128, **(options or {})},
            "think": False,
        })
        tokens = answer["prompt_eval_count"]
        if answer["model"] != MODEL:
            raise ValueError("The capture server returned a different model.")
        metadata = {
            "served_model_id": answer["model"], "runtime": "Ollama 0.40.16 MLX",
            "finish_reason": answer.get("done_reason"),
            "usage": {"prompt_tokens": tokens, "completion_tokens": answer.get("eval_count")},
        }
        text = answer["message"]["content"] or ""
        if not retain:
            return ModelResponse(text, metadata), None
        after = self.latest_file()
        if after is None or before == after:
            raise ValueError("The instrumented runner did not write a new activation capture.")
        path = after[1]
        raw_digest, raw_tokens = path.stem.split("-")
        if int(raw_tokens) != tokens:
            raise ValueError("Activation capture and model metadata differ.")
        states = np.fromfile(path, dtype="<f4").reshape(len(LAYERS), 4096)
        if not np.isfinite(states).all():
            raise ValueError("Non-finite activations.")
        metadata["rendered_prompt_sha256"] = raw_digest
        return ModelResponse(text, metadata), states

    def latest_file(self):
        return max(
            ((path.stat().st_mtime_ns, path) for path in self.folder.glob("*.f32")),
            default=None,
        )


class LlamaCapture:
    model_id = "llama3.1:8b"

    def __init__(self, process, folder, error_log, metadata):
        self.process = process
        self.folder = folder
        self.error_log = error_log
        self.metadata = metadata

    def generate_with_state(self, messages, schema, *, retain, options=None):
        with TemporaryDirectory(dir=self.folder, prefix="trial-") as directory:
            path = Path(directory)
            (path / "prompt.txt").write_text(llama_prompt(messages), encoding="utf-8")
            (path / "schema.json").write_text(json.dumps(schema), encoding="utf-8")
            if options:
                (path / "sampling.json").write_text(json.dumps(options), encoding="utf-8")
            if retain:
                (path / "capture").touch()
            try:
                self.process.stdin.write(f"{path}\n")
                self.process.stdin.flush()
            except BrokenPipeError as error:
                raise ModelRequestError(self.failure()) from error
            ready, _, _ = select.select([self.process.stdout], [], [], 180)
            if not ready:
                raise ModelRequestError("Llama capture timed out.")
            if self.process.stdout.readline().strip() != "ok":
                raise ModelRequestError(self.failure())
            result = json.loads((path / "replay.json").read_text())
            if options and result.get("sampling") != options:
                raise ValueError("The Llama capture helper must be rebuilt for sampled L2 measurements.")
            state = None
            if retain:
                if (result["layers"], result["width"]) != (32, 4096):
                    raise ValueError("Unexpected Llama activation shape.")
                state = np.fromfile(path / "activations.f32", dtype="<f4").reshape(32, 4096)
                state = state[self.metadata["layer_indices"]]
                if not np.isfinite(state).all():
                    raise ValueError("Non-finite Llama activations.")
            return ModelResponse(json.dumps(result["response"]), {
                "served_model_id": self.model_id, "runtime": self.metadata["runtime"],
                "usage": {"prompt_tokens": result["prompt_tokens"]},
            }), state

    def failure(self):
        details = "\n".join(self.error_log.read_text(errors="replace").splitlines()[-10:])
        return f"Llama capture helper exited or did not acknowledge the request.\n{details}"


@contextmanager
def study_capture(model, *, binary=None, calibration_plan=None, captures=None, manifest=None):
    if model == MODEL:
        yield QwenCapture(captures), qwen_metadata(manifest)
        return
    if model != LlamaCapture.model_id:
        raise ValueError(f"Study capture is unavailable for {model}.")

    plan = json.loads(calibration_plan.read_text())
    if plan["model_id"] != model:
        raise ValueError("The calibration plan is for a different model.")
    checkpoint = plan["checkpoint_sha256"]
    gguf = Path.home() / ".ollama/models/blobs" / f"sha256-{checkpoint}"
    if file_hash(gguf) != checkpoint:
        raise ValueError("The local Llama checkpoint differs from the calibration plan.")
    metadata = {
        "model_id": model, "checkpoint_sha256": checkpoint, "runtime": plan["runtime"],
        "capture_position": "final input token, before generation", "layer_indices": plan["layer_indices"],
        "calibration_plan_sha256": file_hash(calibration_plan),
    }
    with TemporaryDirectory(prefix="llama-study-capture-") as directory:
        folder = Path(directory).resolve()
        error_log = folder / "capture.stderr"
        with error_log.open("w", encoding="utf-8") as errors, subprocess.Popen(
            [str(binary.resolve()), str(gguf), "--interactive"],
            stdin=subprocess.PIPE, stdout=subprocess.PIPE, stderr=errors, text=True,
        ) as process:
            try:
                yield LlamaCapture(process, folder, error_log, metadata), metadata
            finally:
                try:
                    process.stdin.close()
                except BrokenPipeError:
                    pass
                try:
                    process.wait(timeout=5)
                except subprocess.TimeoutExpired:
                    process.kill()
                    process.wait()


def write_bundle(output, states, metadata, arrays=None):
    with ZipFile(output, "x", ZIP_DEFLATED) as bundle:
        save_array(bundle, "activations", np.stack(states))
        for name, values in (arrays or {}).items():
            save_array(bundle, name, values)
        bundle.writestr("metadata.json", json.dumps(metadata, indent=2, allow_nan=False) + "\n")


def qwen_metadata(manifest):
    return {
        "model_id": MODEL, "manifest_sha256": file_hash(manifest), "runtime": "Ollama 0.40.16 MLX",
        "capture_position": "last prompt token, before generation", "layer_indices": LAYERS,
    }
