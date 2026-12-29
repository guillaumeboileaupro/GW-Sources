# SPDX-License-Identifier: GPL-3.0-only
"""Leading Newtonian circular point-mass binary, source and observer frames.

SI units throughout. Only the leading quadrupole GW harmonic is modeled.
No tides, mass transfer, eccentricity, spin or relativistic merger model.
"""
from math import exp, isfinite, log, log1p, pi

from gw_constants import G_M3_KG_S2 as G_SI, C_M_S as C_SI


def _positive(value: float, label: str) -> float:
    if not isfinite(value) or value <= 0:
        raise ValueError(f"{label} must be positive and finite")
    return value


def _redshift_factor(redshift: float) -> float:
    if not isfinite(redshift) or redshift < 0:
        raise ValueError("cosmological redshift must be nonnegative and finite")
    return 1 + redshift


def _exp_checked(value: float) -> float:
    try:
        result = exp(value)
    except OverflowError as exc:
        raise ValueError("result outside floating-point range") from exc
    return _positive(result, "result")


def chirp_mass_kg(mass1_kg: float, mass2_kg: float) -> float:
    """Return (m1*m2)^(3/5) / (m1+m2)^(1/5) without SI-mass products."""
    a, b = sorted((_positive(mass1_kg, "mass1"), _positive(mass2_kg, "mass2")))
    return _exp_checked(0.6*log(a) + 0.4*log(b) - 0.2*log1p(a/b))


def source_gw_frequency_hz(mass1_kg: float, mass2_kg: float,
                           separation_m: float) -> float:
    """Twice the source-frame Kepler orbital frequency."""
    a, b = sorted((_positive(mass1_kg, "mass1"), _positive(mass2_kg, "mass2")))
    r = _positive(separation_m, "separation")
    log_total_mass = log(b) + log1p(a/b)
    return _exp_checked(0.5*(log(G_SI)+log_total_mass-3*log(r))-log(pi))


def observed_frequency_hz(source_frequency_hz: float, redshift: float) -> float:
    """Cosmological redshift lowers the received frequency."""
    return _positive(_positive(source_frequency_hz, "source frequency") /
                     _redshift_factor(redshift), "observed frequency")


def source_frequency_derivative_hz_s(chirp_mass: float, source_frequency_hz: float) -> float:
    """Source-frame df_GW/dt from leading quadrupole energy balance."""
    m = _positive(chirp_mass, "chirp mass")
    f = _positive(source_frequency_hz, "source frequency")
    log_time_mass = log(G_SI) + log(m) - 3*log(C_SI)
    return _exp_checked(log(96/5)+(8/3)*log(pi)+(5/3)*log_time_mass+(11/3)*log(f))


def observed_frequency_derivative_hz_s(source_derivative_hz_s: float,
                                       redshift: float) -> float:
    """Transform df/dt at fixed redshift, including time dilation."""
    factor = _redshift_factor(redshift)
    return _positive((_positive(source_derivative_hz_s, "source derivative") /
                      factor) / factor, "observed derivative")
