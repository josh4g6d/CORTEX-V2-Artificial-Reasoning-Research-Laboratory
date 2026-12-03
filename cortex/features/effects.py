"""Causal effect measurement for dictionary features."""

from __future__ import annotations
import numpy as np

def dictionary_effects(model, features, probes):
    """Compute intervention effects for a set of features."""
    return {"effects": [], "baseline": None}
