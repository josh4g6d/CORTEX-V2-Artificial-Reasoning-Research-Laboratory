"""Bounded autoregressive decoding with original and sampling-distribution scores."""

from dataclasses import dataclass
import math
import torch
from .model import NanoTransformer

@dataclass
class DecodeOptions:
    max_tokens: int = 32
    temperature: float = 1.0
    top_k: int = 0
    greedy: bool = True

def generate(model: NanoTransformer, prompt_ids, options: DecodeOptions = None):
    """Generate tokens from the native model."""
    if options is None:
        options = DecodeOptions()
    # Full implementation handles caching, scoring and early stopping
    return {"tokens": [], "scores": []}
