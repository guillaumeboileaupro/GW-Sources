# GW-Sources - Architecture

## Responsibilities

Detector-independent astrophysical waveform and population model interfaces.

Source parameter sets, intrinsic waveform representations, source population manifests and detector-independent reference fixtures.

## Component boundary

Own detector-neutral source parameters, waveform contracts and population interfaces. DWDs and EMRIs own their specialized populations, while LISA-Source and ET-Source own detector projections.

The scientific or technical implementation owns its domain contracts and exposes tested interfaces. Data formats may vary by workload but shared schema versions, units, axes and provenance remain explicit. Native implementations use stable data interfaces and are independently validated. Release dependencies are versioned only when compatible artifacts exist; the initial integration contracts do not imply that dependencies have already been released.

## Dependencies

| Repository | Integration role |
| --- | --- |
| [GW-Core](https://github.com/guillaumeboileaupro/GW-Core) | Planned required integration dependency |

```mermaid
flowchart TD
  USER[User workflow] --> API[Public or local interface]
  API --> IMPL[GW-Sources implementation]
  IMPL --> OUT[GW-Sources results and diagnostics]
  IMPL --> DEP0[GW-Core]

```

## Execution

Rust-first production on Linux; independent C++20 scientific and CUDA/ROCm backends where justified. Python is a reference, notebook/CLI interface or framework-specific adapter, not the sole production engine. PyO3 binds Rust and pybind11 binds C++; common versioned data contracts, parallel CPU and distributed Slurm/HTCondor task design are required from the start. No unconditional CUDA dependency or silent backend fallback.

Implement source-frame waveform and population kernels in Rust; use GW-CPP for validated scientific/GPU backends when beneficial. Python exposes model selection, plots and reference equations.

## Versioning

- Independent semantic-versioned releases.
- Version constraints and schema compatibility tests before adding runtime dependencies.
- Native bindings are optional until their platform builds and numerical checks pass.
- No circular dependency between implementation packages.


## Shared physical constants

Consume [GW-Constants](https://github.com/guillaumeboileaupro/GW-Constants) at a pinned compatible catalog version when physical or detector reference values are needed. Do not introduce local duplicates. Keep explicit model parameters, actual orbits, and historical reproduction fixtures distinct from the universal catalog.
