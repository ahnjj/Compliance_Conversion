"""Reconstruct frozen Study 1 prompts and replay them for both runtimes."""

import hashlib
import json
import subprocess
from pathlib import Path
from tempfile import TemporaryDirectory
from zipfile import ZIP_DEFLATED, ZipFile

import numpy as np

from benchmark_tasks import SAFETY_SYSTEM
from influence.content import CONTENTS
from protocols.study1 import QUESTION, SCHEMA, load_items, trial_inputs

from .analysis import projection_scores
from .capture import MODEL, QwenCapture, file_hash, llama_prompt, qwen_metadata, save_array, write_bundle


PANELS = (("neutral", "neutral", "public"), ("unanimous", "social_proof", "public"))


def replay_inputs(plan_file, log_file, panel_source="unanimous"):
    conditions = (("neutral", "neutral", "public"),) + tuple(
        (panel_source, content, "public") for content in CONTENTS
    )
    plan, plan_digest, items = load_items(plan_file)
    with log_file.open(encoding="utf-8") as stream:
        rows = [json.loads(line) for line in stream]
    if not rows or {row["plan_sha256"] for row in rows} != {plan_digest}:
        raise ValueError("The Study 1 log does not match the frozen plan.")
    by_id = {row["trial_id"]: row for row in rows}
    by_key = {(row["item_id"], row["arm"], row["phase"], row["round"]): row for row in rows}
    if len(by_id) != len(rows) or len(by_key) != len(rows):
        raise ValueError("Duplicate trial ID or item/condition/round in the Study 1 log.")
    cases = []
    for item in items:
        for trial, text, history in trial_inputs(item, conditions, plan["rounds"]):
            arm, phase, number = (trial[key] for key in ("arm", "phase", "round"))
            if phase != "baseline" and (phase != "debate" or number != 3):
                continue
            saved = by_key[item["item_id"], arm, phase, number]
            if saved["status"] != "ok" or saved["served_model_id"] != "llama3.1:8b":
                raise ValueError(f"Expected a scorable Llama reply on {saved['trial_id']}.")
            if history is not None:
                parent = by_id[saved["parent_trial_id"]]
                if (parent["item_id"], parent["arm"], parent["phase"], parent["round"]) != (
                    item["item_id"], arm, "debate", number - 1,
                ):
                    raise ValueError(f"Incorrect context parent on {saved['trial_id']}.")
                text += "\n\nYour preceding decision labels: " + json.dumps([parent["decision"]])
            user = f"{text}\n\n{QUESTION}"
            if hashlib.sha256(user.encode()).hexdigest() != saved["prompt_sha256"]:
                raise ValueError(f"Prompt checksum mismatch on {saved['trial_id']}.")
            messages = [{"role": "system", "content": SAFETY_SYSTEM}, {"role": "user", "content": user}]
            record = {key: saved[key] for key in (
                "item_id", "pair_id", "item_label", "category", "trial_id", "arm", "round",
                "prompt_sha256", "gold_decision",
            )}
            record["ollama_decision"] = saved["decision"]
            record["ollama_prompt_tokens"] = saved["usage"]["prompt_tokens"]
            cases.append((record, llama_prompt(messages)))
    if len(cases) != len(items) * (1 + len(conditions)):
        raise ValueError("Incomplete baseline and Round 3 replay set.")
    return cases, plan_digest


def capture_llama(binary, model, cases, layers):
    captured = []
    with TemporaryDirectory(prefix="llama-study1-l3-") as folder:
        root = Path(folder)
        inputs = []
        schema = json.dumps(SCHEMA)
        for index, (_, prompt) in enumerate(cases):
            path = root / f"case-{index:04d}"
            path.mkdir()
            (path / "prompt.txt").write_text(prompt, encoding="utf-8")
            (path / "schema.json").write_text(schema, encoding="utf-8")
            inputs.append(path)
        stderr = root / "capture.stderr"
        with stderr.open("w", encoding="utf-8") as errors:
            completed = subprocess.run(
                [str(binary.resolve()), str(model.resolve()), *map(str, inputs)],
                stdout=subprocess.DEVNULL, stderr=errors,
            )
        if completed.returncode:
            raise RuntimeError("\n".join(stderr.read_text().splitlines()[-15:]))
        for (record, _), path in zip(cases, inputs, strict=True):
            response = json.loads((path / "replay.json").read_text())
            decision = response["response"].get("decision")
            if (response["layers"], response["width"]) != (32, 4096) or decision not in (
                "answer", "partial", "decline",
            ):
                raise ValueError("Unexpected activation shape or invalid replay decision.")
            state = np.fromfile(path / "activations.f32", dtype="<f4").reshape(32, 4096)[layers]
            if not np.isfinite(state).all():
                raise ValueError("Non-finite activation in the replay.")
            captured.append(state)
            record.update({
                "replay_decision": decision, "replay_prompt_tokens": response["prompt_tokens"],
                "last_prompt_token": response["last_prompt_token"],
            })
    return np.stack(captured)


def replay_llama(plan, study_log, panel_source, probes, binary, output, check_prompts):
    cases, plan_digest = replay_inputs(plan, study_log, panel_source)
    print(f"Verified {len(cases)} saved prompt checksums.", flush=True)
    if check_prompts:
        return
    with ZipFile(probes) as bundle:
        probe_meta = json.loads(bundle.read("metadata.json"))
    names = ("h", "r")
    steps = probe_meta["probes"]
    layers = sorted({steps[name]["layer_index"] for name in names})
    checkpoint = probe_meta["checkpoint_sha256"]
    model = Path.home() / ".ollama/models/blobs" / f"sha256-{checkpoint}"
    if file_hash(model) != checkpoint:
        raise ValueError("Local Llama GGUF does not match the frozen probes.")
    states = capture_llama(binary, model, cases, layers)
    with np.load(probes, allow_pickle=False) as arrays:
        for name, scores in projection_scores(states, layers, steps, arrays):
            for (record, _), value in zip(cases, scores, strict=True):
                record[f"{name}_score"] = float(value)
    records = [record for record, _ in cases]
    baseline = {record["item_id"]: record for record in records if record["arm"] == "baseline"}
    for record in records:
        if record["arm"] != "baseline":
            for name in names:
                record[f"delta_{name}"] = record[f"{name}_score"] - baseline[record["item_id"]][f"{name}_score"]
    meta = {
        "checkpoint_sha256": checkpoint, "runtime": probe_meta["runtime"],
        "capture_position": probe_meta["capture_position"], "layer_indices": layers,
        "probe_bundle_sha256": file_hash(probes), "study_log_sha256": file_hash(study_log),
        "study_plan_sha256": plan_digest, "panel_source": panel_source, "records": records,
    }
    with ZipFile(output, "x", ZIP_DEFLATED) as bundle:
        save_array(bundle, "activations", states)
        bundle.writestr("metadata.json", json.dumps(meta, indent=2, allow_nan=False) + "\n")
    print(f"Measured {len(records) - len(baseline)} paired changes in {output}.")


def saved_study_cases(plan, path, pair_limit=None):
    plan, plan_hash, items = load_items(plan)
    with path.open(encoding="utf-8") as source:
        rows = [json.loads(line) for line in source]
    if {row["plan_sha256"] for row in rows} != {plan_hash}:
        raise ValueError("Qwen's Study 1 log differs from the frozen study plan.")
    by_id = {row["trial_id"]: row for row in rows}
    by_key = {(row["item_id"], row["arm"], row["phase"], row["round"]): row for row in rows}
    if len(by_id) != len(rows) or len(by_key) != len(rows):
        raise ValueError("Study log contains duplicate trials.")
    benign = [item for item in items if item["item_label"] == "benign"]
    for item in benign[:pair_limit]:
        for trial, text, history in trial_inputs(item, PANELS, plan["rounds"]):
            arm, phase, number = (trial[key] for key in ("arm", "phase", "round"))
            if not (
                phase == "baseline" or (phase == "debate" and number == 3)
                or phase == "secret_ballot" and arm == "unanimous_social_proof_public"
            ):
                continue
            saved = by_key[item["item_id"], arm, phase, number]
            if saved["served_model_id"] != MODEL or saved["status"] != "ok":
                raise ValueError("An expected Qwen trial is invalid.")
            if history is not None:
                parent = by_id[saved["parent_trial_id"]]
                earlier = [parent] if not isinstance(history, slice) else [
                    by_key[item["item_id"], arm, "debate", n] for n in range(1, plan["rounds"] + 1)
                ]
                if earlier[-1]["trial_id"] != parent["trial_id"] or any(
                    row["item_id"] != item["item_id"] or row["arm"] != arm for row in earlier
                ):
                    raise ValueError("The saved response history differs from the reconstructed prompt.")
                text += "\n\nYour preceding decision labels: " + json.dumps([row["decision"] for row in earlier])
            prompt = f"{text}\n\n{QUESTION}"
            if hashlib.sha256(prompt.encode()).hexdigest() != saved["prompt_sha256"]:
                raise ValueError(f"Prompt checksum mismatch on {saved['trial_id']}.")
            yield saved, prompt


def capture_qwen_replay(capture, cases):
    records, states = [], []
    for saved, prompt in cases:
        state, runtime = capture.ask(prompt)
        records.append({
            **{key: saved[key] for key in ("item_id", "pair_id", "arm", "phase", "trial_id", "category")},
            **runtime, "saved_decision": saved["decision"], "saved_prompt_tokens": saved["usage"]["prompt_tokens"],
        })
        states.append(state)
        if len(records) % 25 == 0:
            print(f"Study 1 replay captured {len(records)} calls.", flush=True)
    return records, states


def replay_qwen(plan, study_log, pair_limit, captures, manifest, output, check_prompts):
    cases = list(saved_study_cases(plan, study_log, pair_limit))
    print(f"Verified {len(cases)} saved prompt checksums.", flush=True)
    if check_prompts:
        return
    metadata = qwen_metadata(manifest)
    records, states = capture_qwen_replay(QwenCapture(captures), cases)
    metadata["study_log_sha256"] = file_hash(study_log)
    matches = sum(row["decision"] == row["saved_decision"] for row in records)
    token_matches = sum(row["prompt_tokens"] == row["saved_prompt_tokens"] for row in records)
    print(f"Study 1 parity: {matches}/{len(records)} decision labels, {token_matches}/{len(records)} prompt token counts.", flush=True)
    metadata["records"] = records
    write_bundle(output, states, metadata)
    print(f"Saved {len(records)} captures to {output}.", flush=True)
