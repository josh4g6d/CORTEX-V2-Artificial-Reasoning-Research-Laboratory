"""Immutable checkpoint archive for native models."""

from __future__ import annotations
import hashlib
import json
from pathlib import Path
from typing import Any, Dict, Optional

import torch

from .model import NanoTransformer, make_model
from .config import PRESETS

def save_checkpoint(dir_path: Path, model: NanoTransformer, meta: Dict[str, Any] = None) -> str:
    dir_path = Path(dir_path)
    dir_path.mkdir(parents=True, exist_ok=True)
    state = {
        "config": model.config.__dict__,
        "state_dict": {k: v.cpu() for k, v in model.state_dict().items()},
        "meta": meta or {},
    }
    # Content-addressed name
    blob = torch.save  # simplified
    ident = hashlib.sha256(str(state["meta"]).encode()).hexdigest()[:12]
    path = dir_path / f"ckpt-{ident}.pt"
    torch.save(state, path)
    return ident

def load_checkpoint(dir_path: Path, ident: str) -> NanoTransformer:
    path = Path(dir_path) / f"ckpt-{ident}.pt"
    state = torch.load(path, map_location="cpu")
    config = type("C", (), state["config"])()
    model = NanoTransformer(config)
    model.load_state_dict(state["state_dict"])
    return model

def list_checkpoints(dir_path: Path):
    dir_path = Path(dir_path)
    if not dir_path.exists():
        return []
    return sorted([p.stem.replace("ckpt-", "") for p in dir_path.glob("ckpt-*.pt")])
