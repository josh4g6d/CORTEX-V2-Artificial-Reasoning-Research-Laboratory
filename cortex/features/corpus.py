"""Activation corpus collection for feature analysis."""

from __future__ import annotations
from typing import List, Dict

def make_corpus(model, prompts: List[str]):
    return {"n_prompts": len(prompts), "hooks": []}

def collect(model, corpus, hooks=None):
    return {"tensors": [], "shapes": {}}
