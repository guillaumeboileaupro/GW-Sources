# SPDX-License-Identifier: GPL-3.0-only
"""Detector-independent power-law background parameterization."""
from math import exp, isfinite, log


def power_law_omega(frequency_hz: float, reference_hz: float,
                    omega_at_reference: float, spectral_index: float) -> float:
    """Dimensionless Omega(f); reference amplitude and slope are explicit."""
    if not all(isfinite(x) and x > 0 for x in (frequency_hz,reference_hz)):
        raise ValueError("frequencies must be positive and finite")
    if not isfinite(omega_at_reference) or omega_at_reference < 0 or not isfinite(spectral_index):
        raise ValueError("nonnegative finite amplitude and finite slope required")
    if omega_at_reference == 0:
        return 0.0
    try:
        result = exp(log(omega_at_reference)+spectral_index*(log(frequency_hz)-log(reference_hz)))
    except OverflowError as exc:
        raise ValueError("Omega outside floating-point range") from exc
    if not isfinite(result):
        raise ValueError("Omega outside floating-point range")
    return result
