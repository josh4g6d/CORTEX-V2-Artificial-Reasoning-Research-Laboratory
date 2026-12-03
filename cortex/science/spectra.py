"""Fourier / spectral analysis of weights and activations."""

from __future__ import annotations
import numpy as np

def fourier_analysis(weights: np.ndarray, modulus: int = None):
    """Compute frequency spectrum, useful for modular arithmetic circuits."""
    spectrum = np.fft.rfft(weights, axis=-1)
    power = np.abs(spectrum) ** 2
    return {"power": power.tolist(), "freqs": list(range(power.shape[-1]))}
