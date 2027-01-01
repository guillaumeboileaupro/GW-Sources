# SPDX-License-Identifier: GPL-3.0-only
"""Deterministic compact-binary parameter fixture with machine-readable evidence.

    python -m gw_sources.source_evidence OUTPUT_DIRECTORY

A synthetic numerical fixture for notebooks. The binaries are illustrative
parameter sets, not catalogue entries, and only the leading circular
quadrupole is modeled. This is not a phase-accurate waveform.
"""
import argparse
import hashlib
from importlib.metadata import PackageNotFoundError, version
import json
from dataclasses import asdict
from math import cos, pi, sin, sqrt
from pathlib import Path
import platform

from .background import power_law_omega
from .circular_binary import (chirp_mass_kg, observed_frequency_derivative_hz_s,
                              source_frequency_derivative_hz_s, source_gw_frequency_hz)
from .frames import CircularBinary, observed_polarization_amplitudes, rotate_polarization

SCHEMA = "gw-sources/source-evidence/1"
# Independent of the package constants.
G_SI, C_SI = 6.67430e-11, 299792458.
SOLAR_MASS_KG, MPC_M = 1.98841e30, 3.0856775814913673e22  # fixture units
# Source-frame masses in solar masses, source-frame GW frequency in Hz,
# redshift, luminosity distance in Mpc, inclination and polarization in rad.
BINARIES = (
    ("galactic_white_dwarfs", .6, .5, 3e-3, 0., 8e-3, .4, .2),
    ("distant_white_dwarfs", .7, .4, 2e-3, .5, 2900., 1.1, 1.3),
    ("neutron_stars", 1.4, 1.3, 20., .1, 470., 2., 2.9),
    ("early_black_holes", 36., 29., 5., .2, 1000., pi/2, 0.),
)
# Acceptance limits, chosen before evaluation: binary64 evaluation, and the
# truncation error of a central difference.
ROUNDOFF, DIFFERENCE = 1e-12, 1e-7


def _relative(value, reference):
    return abs(value/reference-1)


def _rotated_tensor_error(plus, cross, angle):
    """Compare with an explicit rotation of the 2 x 2 strain tensor."""
    c, s = cos(angle), sin(angle)
    axes = ((c, s), (-s, c))
    h = ((plus, cross), (cross, -plus))
    component = [[sum(a[i]*h[i][j]*b[j] for i in range(2) for j in range(2))
                  for b in axes] for a in axes]
    rotated = rotate_polarization(plus, cross, angle)
    return max(abs(rotated[0]-component[0][0]), abs(rotated[1]-component[0][1]))/abs(plus)


def build():
    """Return (content by file name, evidence dictionary)."""
    errors = dict.fromkeys(("chirp_mass", "kepler", "frequency_derivative", "redshifted_derivative",
                            "amplitude", "frame_round_trip", "polarization_rotation"), 0.)
    difference, listing, validity = 0., [], {}

    def update(name, value):
        errors[name] = max(errors[name], value)

    for name, m1, m2, f, z, distance, inclination, polarization in BINARIES:
        m1, m2, distance = m1*SOLAR_MASS_KG, m2*SOLAR_MASS_KG, distance*MPC_M
        source = CircularBinary(m1, m2, "source", f, "source", z, distance, "luminosity",
                                inclination, polarization)
        observer = source.to_frame("observer")
        total = m1+m2
        separation = (G_SI*total/(pi*f)**2)**(1/3)
        chirp = chirp_mass_kg(m1, m2)
        update("chirp_mass", _relative(chirp, (m1*m2/total)**.6*total**.4))
        update("kepler", _relative(source_gw_frequency_hz(m1, m2, separation), f))
        # Orbital energy loss through the quadrupole luminosity and Kepler's law.
        reduced = m1*m2/total
        power = 32/5*G_SI**4*reduced**2*total**3/(C_SI**5*separation**5)
        shrink = -power/(G_SI*m1*m2/(2*separation**2))
        rate = source_frequency_derivative_hz_s(chirp, f)
        update("frequency_derivative", _relative(rate, -1.5*f*shrink/separation))
        observed_rate = observed_frequency_derivative_hz_s(rate, z)
        update("redshifted_derivative", _relative(observed_rate, source_frequency_derivative_hz_s(
            chirp_mass_kg(observer.mass1_kg, observer.mass2_kg), observer.gw_frequency_hz)))
        # Exact leading-order track f(t) = f (1-t/tau)^(-3/8).
        tau, step = 3*f/(8*rate), 1e-4
        numeric = f*((1-step)**(-3/8)-(1+step)**(-3/8))/(2*step*tau)
        difference = max(difference, _relative(numeric, rate))
        # The same strain from source-frame values and comoving distance D_L/(1+z).
        plus, cross = observed_polarization_amplitudes(observer)
        scale = 4*(G_SI*chirp)**(5/3)*(pi*f)**(2/3)/(C_SI**4*distance/(1+z))
        update("amplitude", max(abs(plus/scale-(1+cos(inclination)**2)/2),
                                abs(cross/scale-cos(inclination))))
        back = observer.to_distance("angular_diameter").to_distance("luminosity").to_frame("source")
        update("frame_round_trip", max(_relative(getattr(back, k), getattr(source, k)) for k in (
            "mass1_kg", "mass2_kg", "gw_frequency_hz", "distance_m")))
        update("polarization_rotation", _rotated_tensor_error(plus, cross, polarization))
        listing.append({"id": name, "source": asdict(source), "observer": asdict(observer),
                        "observer_chirp_mass_kg": chirp*(1+z),
                        "observer_frequency_derivative_hz_s": observed_rate,
                        "plus_amplitude": plus, "cross_amplitude": cross,
                        "rotated_plus_cross": list(rotate_polarization(plus, cross, polarization))})
        validity[name] = {"orbital_speed_over_c": sqrt(G_SI*total/separation)/C_SI,
                          "separation_over_gravitational_radius": separation*C_SI**2/(G_SI*total),
                          "time_to_coalescence_source_s": tau}

    frequencies = [10**(i/4) for i in range(-16, 9)]
    background = [power_law_omega(v, 25., 2e-9, 2/3) for v in frequencies]
    power_law = max(_relative(o, 2e-9*(v/25)**(2/3)) for v, o in zip(frequencies, background))
    checks = {f"{k}_error": (v, ROUNDOFF) for k, v in errors.items()}
    checks["power_law_error"] = (power_law, ROUNDOFF)
    checks["chirp_finite_difference_error"] = (difference, DIFFERENCE)
    config = {"solar_mass_kg": SOLAR_MASS_KG, "mpc_m": MPC_M,
              "binaries": [list(row) for row in BINARIES],
              "background": {"reference_hz": 25., "omega_at_reference": 2e-9, "slope": 2/3}}
    files = {"binaries.json": listing,
             "background.json": {"frequency_hz": frequencies, "omega": background}}
    return files, _evidence(config, checks, {"validity": validity})


def _version(name):
    try:
        return version(name)
    except PackageNotFoundError:
        return "not installed"


def _evidence(config, checks, measurements):
    evidence = {
        "schema": SCHEMA, "qualification": "numerical fixture", "configuration": config,
        "configuration_sha256": hashlib.sha256(
            json.dumps(config, sort_keys=True).encode()).hexdigest(),
        "environment": {**{name: _version(name) for name in ("gw-sources", "gw-constants")},
                        "python": platform.python_version(), "machine": platform.machine()},
        "checks": {name: {"value": value, "limit": limit, "passed": bool(value <= limit)}
                   for name, (value, limit) in checks.items()},
        "measurements": measurements,
    }
    evidence["passed"] = all(c["passed"] for c in evidence["checks"].values())
    return evidence


def write(directory: Path) -> dict:
    """Write into a new directory; an existing one is never modified."""
    files, evidence = build()
    directory = Path(directory)
    directory.mkdir(parents=True)
    evidence["files_sha256"] = {}
    for name, content in files.items():
        (directory/name).write_text(
            json.dumps(content, indent=1, allow_nan=False)+"\n", encoding="ascii")
        evidence["files_sha256"][name] = hashlib.sha256((directory/name).read_bytes()).hexdigest()
    (directory/"evidence.json").write_text(
        json.dumps(evidence, indent=2, sort_keys=True, allow_nan=False)+"\n", encoding="ascii")
    return evidence


def main(argv=None) -> int:
    parser = argparse.ArgumentParser(description=__doc__.splitlines()[0])
    parser.add_argument("directory", type=Path)
    args = parser.parse_args(argv)
    evidence = write(args.directory)
    print(json.dumps(evidence, indent=2, sort_keys=True))
    return 0 if evidence["passed"] else 1


if __name__ == "__main__":
    raise SystemExit(main())
