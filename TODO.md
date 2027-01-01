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

- SRC-01.1: `gw_sources.frames` records mass and frequency frames separately, redshift, distance convention, inclination and polarization, and rejects incompatible frames. Close the checkpoint after the Linux CI job passes.

## Current spectral research implementation

- An explicit reference-amplitude power law complements the circular-binary reference. See [validation](docs/VALIDATION.md). Further acceptance criteria remain open.

## Observation and spectral qualification checkpoints

- [ ] Establish a single detector-independent circular binary reference with source-frame mass/frequency and observer-frame redshift, distance and polarization; check Kepler frequency, chirp scaling and amplitude against an independent waveform calculation before population mixtures.
- [ ] Attach source family, approximation domain, reference frame and time/frequency conventions to waveform outputs; test rejection of incompatible frames by LISA/ET adapters.

## Next integrated scientific milestones (2026-12-29)

- [ ] **SRC-02.2**: Define a shared complex harmonic and time-domain polarization waveform contract with phase origin, right-handed sky/propagation vectors, units and frequency frame. Independently verify circular-binary plus/cross amplitude and phase, then pass the same fixture to LISA-Source and ET-Source.
- [ ] **SRC-03.2**: Define component-level truth and subgroup weight metadata for foreground mixtures without imposing a detector response. Verify count/rate/strain distinctions and finite-observation residual support with DWDs/EMRIs.

## Native-first architecture correction

- [ ] **Native production gate**: Implement source-frame waveform and population kernels in Rust; use GW-CPP for validated scientific/GPU backends when beneficial. Python exposes model selection, plots and reference equations. Record owned native API, shared data schema, independent scientific parity, Linux build, parallel CPU and bounded-memory measurements. Qualify CUDA/ROCm and distributed execution by workload; do not close this gate on documentation or Python-only tests.
- [ ] **Constants and configuration gate**: Audit all physical literals and consume versioned GW-Constants where applicable; retain explicit configuration, reference fixtures and historical parameter sets; test unit and binary64 parity.

- [x] Replace audited production physical literals with GW-Constants 9fe32be; unchanged nominal model choices and independent test values. Verify remaining literals as model inputs or dedicated reference cases.
