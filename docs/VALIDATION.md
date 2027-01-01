# Validation

A detector-independent Python reference implements SI chirp mass, circular Kepler GW frequency, quadrupole frequency evolution, and fixed-redshift observer-frame transformations.

| Qualification | Evidence |
| --- | --- |
| Contract tests | Valid and invalid inputs, units, dimensions and schema compatibility. |
| Numerical checks | Explicit reference equations or calculations, independent fixtures and tolerances. |
| Integration | Versioned dependencies and reproducible end-to-end examples. |
| Performance | Input size, CPU/GPU model, wall time, peak memory, precision and scaling. |
| Release | Linux installation, artifact integrity and documented limitations. |

## Domain-specific checks

- SRC-01: Define masses, redshift, distance, orientation, polarization and reference frame conventions.
- SRC-02: Implement and validate source-specific models against identified physical references; do not assume one parameterization fits all sources.
- SRC-03: Represent sampling distributions, weights, selection conditions and uncertainty without detector-specific projections.
- SRC-04: Check dimensions, parameter domains, numerical convergence, normalization and reference comparisons.
- SRC-05: Release independent Python API, CLI and notebook examples using synthetic fixtures.

Scientific results and performance targets are not established by documentation or contract tests alone.

## Implemented numerical reference and current limitations

- SRC-01.1 / SRC-02.1: analytic tests cover chirp mass symmetry, Kepler frequency, redshift and time dilation, quadrupole energy balance and redshifted chirp-mass equivalence. Relative comparison tolerances are 1e-13 to 2e-13.
- References: [The Evolution of Compact Binary Star Systems](https://link.springer.com/article/10.12942/lrr-2014-3), section 3.1.2; [Cosmic Variance in the Nanohertz Gravitational Wave Background](https://iopscience.iop.org/article/10.3847/0004-637X/819/2/163), section 2.4.
- Limitations: leading Newtonian circular point-mass approximation only; no tides, mass transfer, eccentricity, spin, relativistic merger, full waveform or detector projection.

## Spectral research reference

- SRC-03.1: dimensionless Omega power law tests cover reference normalization, compact-binary slope 2/3 and invalid frequencies. This is a phenomenological template, not a population synthesis.
- Scientific reference: [Spectral separation of the stochastic gravitational-wave background for LISA](https://doi.org/10.1103/PhysRevD.103.103529).

## Source and observer frames (SRC-01.1)

| Quantity | Convention |
| --- | --- |
| Mass, GW frequency | SI, each labelled `source` or `observer`; M_obs = (1+z) M_src, f_obs = f_src/(1+z) |
| Distance | m, `luminosity`, `transverse_comoving` or `angular_diameter`; D_L = (1+z) D_M = (1+z)^2 D_A |
| Inclination | rad in [0, pi], orbital angular momentum to source-observer propagation direction |
| Polarization | rad in [0, pi), right-handed rotation of the wave basis about the propagation direction |

- `tests/test_frames.py` checks hand-evaluated values, frame and distance round trips (relative tolerance 2e-13), mixed-frame catalogue entries and rejection of incompatible frames, including at z=0.
- Independent amplitude reference: numerical second derivatives of the mass quadrupole of two orbiting point masses, in the source frame with transverse comoving distance, agree with the observer-frame amplitudes with luminosity distance for five inclinations at z=0 and z=1.7. The 2e-6 tolerance covers the central-difference truncation error.
- Polarization rotation is compared with explicit contraction of the strain tensor in the rotated basis.
- Limitations: leading quadrupole of circular Newtonian binaries; no peculiar velocity, lensing, cosmological distance calculation, waveform phase or detector projection. This is a Python reference; the native production gate remains open.
