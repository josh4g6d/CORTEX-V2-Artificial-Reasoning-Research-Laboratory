"""Longitudinal studies and explicit candidate-mechanism evidence tracking."""

from .analysis import centered_cka, procrustes_fit, seed_summary, spectral_profile
from .hypotheses import HYPOTHESES, EvidenceBook, recommend

__all__ = [
    "HYPOTHESES",
    "EvidenceBook",
    "recommend",
    "centered_cka",
    "procrustes_fit",
    "seed_summary",
    "spectral_profile",
]
