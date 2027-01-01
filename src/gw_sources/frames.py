# SPDX-License-Identifier: GPL-3.0-only
"""Explicit source/observer frame contract for circular binaries.

SI units and radians. "source" means at the source, outside cosmological
redshift; "observer" means redshifted to a detector at rest in the cosmic
frame. Peculiar velocity, lensing and detector motion are not modeled.
"""
from dataclasses import dataclass, replace
from math import cos, exp, isfinite, log, pi, sin

from gw_constants import G_M3_KG_S2 as G_SI, C_M_S as C_SI

from .circular_binary import chirp_mass_kg

FRAMES = ("source", "observer")
# Exponent n in D_L = (1+z)^n * D for each supported convention.
DISTANCE_EXPONENTS = {"luminosity": 0, "transverse_comoving": 1, "angular_diameter": 2}


def _frame(value: str) -> str:
    if value not in FRAMES:
        raise ValueError("frame must be 'source' or 'observer'")
    return value


@dataclass(frozen=True)
class CircularBinary:
    """Binary parameters with a declared frame for each redshifted quantity.

    Mass and frequency frames are separate because catalogues often mix them.
    Inclination is the angle between orbital angular momentum and the
    propagation direction from source to observer. Polarization is the angle
    that rotates the wave basis (p, q) right-handedly about that direction.
    """
    mass1_kg: float
    mass2_kg: float
    mass_frame: str
    gw_frequency_hz: float
    frequency_frame: str
    redshift: float
    distance_m: float
    distance_convention: str
    inclination_rad: float
    polarization_rad: float

    def __post_init__(self) -> None:
        for name in ("mass1_kg", "mass2_kg", "gw_frequency_hz", "distance_m"):
            value = getattr(self, name)
            if not isfinite(value) or value <= 0:
                raise ValueError(f"{name} must be positive and finite")
        _frame(self.mass_frame)
        _frame(self.frequency_frame)
        if self.distance_convention not in DISTANCE_EXPONENTS:
            raise ValueError("unsupported distance convention")
        if not isfinite(self.redshift) or self.redshift < 0:
            raise ValueError("cosmological redshift must be nonnegative and finite")
        if not isfinite(self.inclination_rad) or not 0 <= self.inclination_rad <= pi:
            raise ValueError("inclination must lie in [0, pi]")
        if not isfinite(self.polarization_rad) or not 0 <= self.polarization_rad < pi:
            raise ValueError("polarization must lie in [0, pi)")

    def to_frame(self, frame: str) -> "CircularBinary":
        """Express masses and frequency in one frame; M(1+z) and f/(1+z)."""
        _frame(frame)
        factor = 1+self.redshift
        mass = 1. if self.mass_frame == frame else (
            factor if frame == "observer" else 1/factor)
        frequency = 1. if self.frequency_frame == frame else (
            1/factor if frame == "observer" else factor)
        return replace(self, mass1_kg=self.mass1_kg*mass, mass2_kg=self.mass2_kg*mass,
                       gw_frequency_hz=self.gw_frequency_hz*frequency,
                       mass_frame=frame, frequency_frame=frame)

    def require_frame(self, frame: str) -> None:
        """Reject mixed or unexpected frames, including at zero redshift."""
        _frame(frame)
        if self.mass_frame != frame or self.frequency_frame != frame:
            raise ValueError(
                f"expected {frame}-frame parameters, got mass in {self.mass_frame} "
                f"and frequency in {self.frequency_frame} frame")

    def to_distance(self, convention: str) -> "CircularBinary":
        """Convert distance at fixed redshift, D_L=(1+z)D_M=(1+z)^2 D_A."""
        if convention not in DISTANCE_EXPONENTS:
            raise ValueError("unsupported distance convention")
        power = DISTANCE_EXPONENTS[self.distance_convention]-DISTANCE_EXPONENTS[convention]
        return replace(self, distance_m=self.distance_m*(1+self.redshift)**power,
                       distance_convention=convention)


def observed_polarization_amplitudes(binary: CircularBinary) -> tuple[float, float]:
    """Leading-quadrupole (plus, cross) amplitudes in the principal wave basis.

    h0 = 4 (G M_c)^(5/3) (pi f)^(2/3) / (c^4 D_L) with observer-frame M_c, f.
    Return h0*(1+cos^2 i)/2 and the signed h0*cos i. The polarization angle
    is not applied; the time-dependent phase convention is outside this API.
    """
    binary.require_frame("observer")
    if binary.distance_convention != "luminosity":
        raise ValueError("observer-frame amplitude requires luminosity distance")
    chirp = chirp_mass_kg(binary.mass1_kg, binary.mass2_kg)
    h0 = exp(log(4)+(5/3)*(log(G_SI)+log(chirp))+(2/3)*log(pi*binary.gw_frequency_hz)
             -4*log(C_SI)-log(binary.distance_m))
    c = cos(binary.inclination_rad)
    return h0*(1+c*c)/2, h0*c


def rotate_polarization(plus: complex, cross: complex,
                        angle_rad: float) -> tuple[complex, complex]:
    """Components in a basis rotated by angle about the propagation direction.

    p' = p cos(a) + q sin(a), q' = -p sin(a) + q cos(a), with e_plus=pp-qq
    and e_cross=pq+qp. Strain components therefore rotate by twice the angle.
    """
    if not isfinite(angle_rad):
        raise ValueError("polarization angle must be finite")
    c, s = cos(2*angle_rad), sin(2*angle_rad)
    return plus*c+cross*s, cross*c-plus*s
