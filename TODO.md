# GW-Sources - Backlog

- [ ] **SRC-01 - Specify waveform and source interfaces**: Define masses, redshift, distance, orientation, polarization and reference frame conventions.
- [ ] **SRC-02 - Define source model families**: Implement and validate source-specific models against identified physical references; do not assume one parameterization fits all sources.
- [ ] **SRC-03 - Implement population interfaces**: Represent sampling distributions, weights, selection conditions and uncertainty without detector-specific projections.
- [ ] **SRC-04 - Validate waveform and population contracts**: Check dimensions, parameter domains, numerical convergence, normalization and reference comparisons.
- [ ] **SRC-05 - Package source interfaces**: Release independent Python API, CLI and notebook examples using synthetic fixtures.

## Implementation checkpoints

Complete these checkpoints within their parent tasks; keep the parent open until its acceptance checks are satisfied.

- [ ] **SRC-01.1 - Distinguish source and observer frames**: Record mass and frequency frame, redshift, distance convention, inclination and polarization. Test round trips and explicit rejection of incompatible frames.
- [ ] **SRC-02.1 - Specify compact-binary waveform families**: Expose documented BBH, BNS and other supported waveform adapters with parameter domains and termination rules; compare each with an independent reference.
- [ ] **SRC-03.1 - Compose foreground population distributions**: Define weighted samples, rates, selection and uncertainty independently of detector response. Check population normalization and sums over disjoint subsets.
- [ ] **SRC-04.1 - Validate spectral contributions**: Check positive finite spectra, frequency scaling within stated approximation domains, redshift handling and sensitivity to discretization.

## Current implementation evidence

- SRC-01.1, SRC-02.1: A detector-independent Python reference implements SI chirp mass, circular Kepler GW frequency, quadrupole frequency evolution, and fixed-redshift observer-frame transformations. See [validation](docs/VALIDATION.md). Checkpoints remain open for the outstanding acceptance criteria.

## Current spectral research implementation

- An explicit reference-amplitude power law complements the circular-binary reference. See [validation](docs/VALIDATION.md). Further acceptance criteria remain open.

## Observation and spectral qualification checkpoints

- [ ] Establish a single detector-independent circular binary reference with source-frame mass/frequency and observer-frame redshift, distance and polarization; check Kepler frequency, chirp scaling and amplitude against an independent waveform calculation before population mixtures.
- [ ] Attach source family, approximation domain, reference frame and time/frequency conventions to waveform outputs; test rejection of incompatible frames by LISA/ET adapters.

## Next integrated scientific milestones (2026-12-29)

- [ ] **SRC-02.2**: Define a shared complex harmonic and time-domain polarization waveform contract with phase origin, right-handed sky/propagation vectors, units and frequency frame. Independently verify circular-binary plus/cross amplitude and phase, then pass the same fixture to LISA-Source and ET-Source.
- [ ] **SRC-03.2**: Define component-level truth and subgroup weight metadata for foreground mixtures without imposing a detector response. Verify count/rate/strain distinctions and finite-observation residual support with DWDs/EMRIs.
