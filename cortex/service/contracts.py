"""Pydantic / data contracts for the local API."""

from __future__ import annotations
from typing import Any, Optional
from pydantic import BaseModel

class RunRequest(BaseModel):
    question_id: str
    preset: str = "Nano-Micro"
    mode: str = "detailed"
    seed: int = 42
    max_tokens: int = 32

class StatusResponse(BaseModel):
    version: str
    status: str
    jobs: int
