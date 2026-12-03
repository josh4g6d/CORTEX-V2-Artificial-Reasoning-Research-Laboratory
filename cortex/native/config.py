"""Configuration and presets for the native Nano transformer."""

from __future__ import annotations
from dataclasses import dataclass
from typing import Dict

@dataclass(frozen=True)
class NanoConfig:
    vocab_size: int = 512
    width: int = 64
    n_layers: int = 2
    n_heads: int = 4
    max_seq: int = 128
    dropout: float = 0.0

PRESETS: Dict[str, NanoConfig] = {
    "Nano-Micro": NanoConfig(width=64, n_layers=2, n_heads=4),
    "Nano-Lite": NanoConfig(width=96, n_layers=3, n_heads=4),
    "Nano-Standard": NanoConfig(width=128, n_layers=4, n_heads=8),
    "Nano-Deep": NanoConfig(width=128, n_layers=6, n_heads=8),
    "Nano-Sparse": NanoConfig(width=64, n_layers=2, n_heads=4),
}

def hook_schema(config: NanoConfig):
    """Return the list of observable hook sites."""
    sites = ["embed"]
    for i in range(config.n_layers):
        sites += [f"block{i}.attn", f"block{i}.mlp", f"block{i}.resid"]
    sites.append("final_norm")
    return sites
