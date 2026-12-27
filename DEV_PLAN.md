# GW-Sources - Development plan

## 1. SRC-01 - Specify waveform and source interfaces

Define masses, redshift, distance, orientation, polarization and reference frame conventions.

**Deliverable:** implementation, documented interface, reproducible tests and validation evidence for this capability.

**Completion:** unit and integration checks pass; any applicable numerical accuracy and resource measurements are recorded.

## 2. SRC-02 - Define source model families

Implement and validate source-specific models against identified physical references; do not assume one parameterization fits all sources.

**Deliverable:** implementation, documented interface, reproducible tests and validation evidence for this capability.

**Completion:** unit and integration checks pass; any applicable numerical accuracy and resource measurements are recorded.

## 3. SRC-03 - Implement population interfaces

Represent sampling distributions, weights, selection conditions and uncertainty without detector-specific projections.

**Deliverable:** implementation, documented interface, reproducible tests and validation evidence for this capability.

**Completion:** unit and integration checks pass; any applicable numerical accuracy and resource measurements are recorded.

## 4. SRC-04 - Validate waveform and population contracts

Check dimensions, parameter domains, numerical convergence, normalization and reference comparisons.

**Deliverable:** implementation, documented interface, reproducible tests and validation evidence for this capability.

**Completion:** unit and integration checks pass; any applicable numerical accuracy and resource measurements are recorded.

## 5. SRC-05 - Package source interfaces

Release independent Python API, CLI and notebook examples using synthetic fixtures.

**Deliverable:** implementation, documented interface, reproducible tests and validation evidence for this capability.

**Completion:** unit and integration checks pass; any applicable numerical accuracy and resource measurements are recorded.

## Release sequence

1. Qualify the initial interface and independent synthetic fixtures.
2. Implement the domain-specific functionality and compare against documented references.
3. Integrate compatible dependency releases with contract tests.
4. Qualify Linux distribution artifacts and document limitations.
