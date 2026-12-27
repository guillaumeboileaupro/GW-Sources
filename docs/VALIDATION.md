# Validation

The scientific requirements and interface design are defined. Model implementations and physical validation are planned.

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
