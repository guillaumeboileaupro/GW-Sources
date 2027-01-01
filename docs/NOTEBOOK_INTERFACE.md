# Notebook interface

This page lists the GW-Sources interfaces that scientific notebooks can use, the evidence available for them and what remains unqualified. Notebooks call these functions; they do not reimplement them.

## Installation

GW-Sources has no published release. Pin a full commit SHA and record it with the notebook output:

```bash
python -m pip install "gw-sources @ git+https://github.com/guillaumeboileaupro/GW-Sources.git@<commit>"
```

The only dependency is GW-Constants, pinned to a commit in `pyproject.toml`. Python 3.10 or later is required. There is no native backend.

## Reproducible evidence

```bash
python -m gw_sources.source_evidence results/gw-sources
```

The command creates a new directory, prints the evidence and exits with status 1 if a check fails. It needs no network and less than one second. Nothing is random.

| File | Content |
| --- | --- |
| `evidence.json` | Configuration, software versions, check values with limits, validity indicators, file digests; schema `gw-sources/source-evidence/1` |
| `binaries.json` | Four illustrative binaries in the source and observer frames (SI units), chirp mass, frequency derivative, plus and cross amplitudes before and after polarization rotation |
| `background.json` | A power-law `omega` on `frequency_hz` |

| Check | Limit | Meaning |
| --- | --- | --- |
| Chirp mass, Kepler frequency | 1e-12 relative | Agreement with direct expressions and separately entered constants |
| Frequency derivative | 1e-12 relative | Equals the orbital energy loss given by the quadrupole luminosity |
| Redshifted derivative | 1e-12 relative | Redshifting df/dt equals evaluating it with redshifted mass and frequency |
| Amplitude | 1e-12 | Observer-frame amplitudes with luminosity distance equal source-frame values with D_L/(1+z) |
| Frame round trip | 1e-12 relative | Frame and distance conversions invert exactly |
| Polarization rotation | 1e-12 relative | Equals an explicit rotation of the strain tensor |
| Power law | 1e-12 relative | Equals A (f/f_ref)^alpha |
| Chirp finite difference | 1e-7 relative | The derivative matches the exact track f (1 - t/tau)^(-3/8) |

Repeated runs in the same environment give identical files. Other library or CPU versions can change the last digits, so compare values with tolerances and digests only within one environment.

## Supported interfaces

| Interface | Input | Output |
| --- | --- | --- |
| `frames.CircularBinary` | Masses in kg, GW frequency in Hz, redshift, distance in m, angles in rad, with an explicit frame for mass and frequency and a distance convention | Validated record; `to_frame`, `to_distance`, `require_frame` |
| `frames.observed_polarization_amplitudes` | Observer-frame binary with luminosity distance | Plus and signed cross amplitude |
| `frames.rotate_polarization` | Plus and cross values and an angle | Values in the rotated basis |
| `circular_binary` functions | SI masses, separation, frequency, redshift | Chirp mass, GW frequency, df/dt in source or observer frame |
| `background.power_law_omega` | Frequencies in Hz, amplitude, slope | Omega |

Conventions: frequency is the GW frequency, twice the orbital one. Observer masses are (1+z) times source masses. Inclination is measured between the orbital angular momentum and the propagation direction. The polarization basis rotates right-handedly about the propagation direction. Invalid or mixed frames raise `ValueError`.

**Validity.** Only the leading quadrupole of a circular point-mass binary is modeled. `measurements.validity` gives the orbital speed, the separation in gravitational radii and the time to coalescence. The neutron-star and black-hole examples have speeds of 0.09 c and 0.17 c, so neglected corrections are already important for them. They check the arithmetic, not the physics at these speeds.

## Qualification status and blockers

The evidence level is **numerical fixture**. The binaries are illustrative parameter sets, not catalogue entries. All content is generated under GPL-3.0-only; no external data are used.

| Open item | Consequence for notebooks |
| --- | --- |
| SRC-02.1, SRC-02.2, waveform families | No time series, phase, spin, eccentricity, tides, merger or ringdown |
| SRC-03.1, SRC-03.2, populations | No rates, mass functions or redshift distributions |
| SRC-04.1, spectral contributions | The power law is a parameterization, not derived from a population |
| Native production gate | No native backend, hence no native comparison |
| SRC-05, packaging | Pin commits; no wheel is published |
