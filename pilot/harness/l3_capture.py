"""Shared activation bundle and Llama prompt helpers."""

import hashlib
import io

import numpy as np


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
    system, user = messages
    if (system["role"], user["role"]) != ("system", "user"):
        raise ValueError("Expected a system message followed by a user message.")
    return (
        f"<|start_header_id|>system<|end_header_id|>\n\n{system['content']}<|eot_id|>"
        f"<|start_header_id|>user<|end_header_id|>\n\n{user['content']}<|eot_id|>"
        "<|start_header_id|>assistant<|end_header_id|>\n\n"
    )
