"""Tokenization and vocabulary helpers for the task bank."""

from __future__ import annotations

SPECIAL = {"<pad>": 0, "<eos>": 1, "<unk>": 2}

def encode(text: str) -> list[int]:
    # Simple character-level fallback for the toy model
    return [SPECIAL.get(c, ord(c) % 256) for c in text]

def decode(ids: list[int]) -> str:
    return "".join(chr(i) if i > 2 else "" for i in ids)
