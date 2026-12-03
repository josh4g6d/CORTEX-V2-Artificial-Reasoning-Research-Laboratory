"""Application home, serving and utility helpers."""

from __future__ import annotations
from pathlib import Path
import json

def application_home() -> Path:
    return Path.home() / "CORTEX-data"

def json_bytes(obj) -> bytes:
    return json.dumps(obj, indent=2).encode("utf-8")

def atomic_bytes(path: Path, data: bytes):
    path = Path(path)
    tmp = path.with_suffix(path.suffix + ".tmp")
    tmp.write_bytes(data)
    tmp.replace(path)

def serve(port: int = 8740, data_dir: Path = None):
    from cortex.service.app import create_app
    import uvicorn
    app = create_app(data_dir)
    uvicorn.run(app, host="127.0.0.1", port=port)

def request_stop():
    pass  # graceful shutdown hook

def set_threads(n: int):
    import torch
    torch.set_num_threads(n)
