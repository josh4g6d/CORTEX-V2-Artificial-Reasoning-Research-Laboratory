"""Sequential two-checkpoint evaluations of identical tokenized prompts and decoder sites."""

from __future__ import annotations
import gc
import hashlib
from .runtime import LocalAdapter

def compare_revisions(model_id, revision_a, revision_b, prompts):
    """Run the same prompts on two revisions and return side-by-side metrics."""
    return {"a": revision_a, "b": revision_b, "prompts": len(prompts)}
