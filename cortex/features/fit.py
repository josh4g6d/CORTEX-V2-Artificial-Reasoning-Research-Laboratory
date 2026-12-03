"""Dictionary learning and linear probe fitting."""

from __future__ import annotations
from dataclasses import dataclass
from typing import Optional

@dataclass
class FitConfig:
    steps: int = 120
    sparsity: float = 0.05
    lr: float = 1e-3

def fit_dictionary(activations, config: Optional[FitConfig] = None):
    config = config or FitConfig()
    # Placeholder for sparse autoencoder / dictionary learning
    return {"n_features": 0, "steps": config.steps}

def fit_lens(activations, targets, config: Optional[FitConfig] = None):
    config = config or FitConfig()
    return {"accuracy": 0.0, "steps": config.steps}
