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

## Implementation sequence and acceptance

Own detector-neutral source parameters, waveform contracts and population interfaces. DWDs and EMRIs own their specialized populations, while LISA-Source and ET-Source own detector projections.

Start with contracts and independently runnable synthetic fixtures. Implement model families in isolation; integrate only compatible interfaces. Run scientific reference comparisons separately from software checks.

| Checkpoint | Parent | Work | Acceptance evidence |
| --- | --- | --- | --- |
| SRC-01.1 | SRC-01 | Distinguish source and observer frames | Record mass and frequency frame, redshift, distance convention, inclination and polarization. Test round trips and explicit rejection of incompatible frames. |
| SRC-02.1 | SRC-02 | Specify compact-binary waveform families | Expose documented BBH, BNS and other supported waveform adapters with parameter domains and termination rules; compare each with an independent reference. |
| SRC-03.1 | SRC-03 | Compose foreground population distributions | Define weighted samples, rates, selection and uncertainty independently of detector response. Check population normalization and sums over disjoint subsets. |
| SRC-04.1 | SRC-04 | Validate spectral contributions | Check positive finite spectra, frequency scaling within stated approximation domains, redshift handling and sensitivity to discretization. |

Record the exact test command, input/model versions, expected quantities and tolerance rationale in the validation documentation. Mark a checkpoint complete only when its required evidence exists.

## Native production gate

Rust-first production on Linux; independent C++20 scientific and CUDA/ROCm backends where justified. Python is a reference, notebook/CLI interface or framework-specific adapter, not the sole production engine. PyO3 binds Rust and pybind11 binds C++; common versioned data contracts, parallel CPU and distributed Slurm/HTCondor task design are required from the start. No unconditional CUDA dependency or silent backend fallback.

Implement source-frame waveform and population kernels in Rust; use GW-CPP for validated scientific/GPU backends when beneficial. Python exposes model selection, plots and reference equations.

1. Inventory validated reference kernels and boundary contracts.
2. Implement independent Rust production libraries and C++ scientific/GPU kernels by demonstrated need; expose safe PyO3/pybind11 adapters.
3. Compare against Python/reference physics using versioned constants, data, seeds and tolerances.
4. Measure parallel scaling, memory, deterministic CPU behavior and supported GPU/HPC execution through GW-Compute; preserve Linux-only qualification.

Python-only implementation is not production completion.
