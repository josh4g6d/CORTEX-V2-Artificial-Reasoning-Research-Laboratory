"""Readout heads and residual stream probes for the native model."""

from __future__ import annotations
import torch
import torch.nn as nn

class LinearReadout(nn.Module):
    def __init__(self, width: int, n_classes: int):
        super().__init__()
        self.proj = nn.Linear(width, n_classes)

    def forward(self, residual):
        return self.proj(residual)
