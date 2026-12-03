"""Twenty fixed research questions (maths + logic)."""

from __future__ import annotations
from typing import Dict, List

CASES: List[Dict] = [
    {"id": "M01", "family": "modular_addition", "prompt": "(17 + 29) mod 113", "answer": "46"},
    {"id": "M02", "family": "modular_addition", "prompt": "(5 + 8) mod 17", "answer": "13"},
    # ... full 20 cases are in the original source
]

def list_questions():
    return [{"id": c["id"], "family": c["family"], "prompt": c["prompt"]} for c in CASES]

def get_case(qid: str):
    for c in CASES:
        if c["id"] == qid:
            return c
    raise KeyError(qid)
