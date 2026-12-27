# GW-Sources - Requirements

## Purpose

Detector-independent astrophysical waveform and population model interfaces.

## Deliverables

Source parameter sets, intrinsic waveform representations, source population manifests and detector-independent reference fixtures.

## Functional requirements

### SRC-01 - Specify waveform and source interfaces

Define masses, redshift, distance, orientation, polarization and reference frame conventions.

### SRC-02 - Define source model families

Implement and validate source-specific models against identified physical references; do not assume one parameterization fits all sources.

### SRC-03 - Implement population interfaces

Represent sampling distributions, weights, selection conditions and uncertainty without detector-specific projections.

### SRC-04 - Validate waveform and population contracts

Check dimensions, parameter domains, numerical convergence, normalization and reference comparisons.

### SRC-05 - Package source interfaces

Release independent Python API, CLI and notebook examples using synthetic fixtures.

## Quality requirements

- Inputs, units, conventions and supported parameter domains are documented.
- Invalid inputs fail explicitly rather than producing ambiguous results.
- Public interfaces, configuration schemas and release compatibility are tested.
- Numerical claims require reproducible reference calculations and documented tolerances.
- Performance evidence includes elapsed time, memory use, data size and numerical agreement.
- Linux releases include installation and direct-use examples.

## Operational acceptance

The [implementation sequence](DEV_PLAN.md#implementation-sequence-and-acceptance) defines concrete, independently testable checkpoints for the functional requirements. The [backlog](TODO.md#implementation-checkpoints) tracks the corresponding implementation status.
