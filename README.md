# GW-Sources

Detector-independent astrophysical waveform and population model interfaces.

## Scope

Source parameter sets, intrinsic waveform representations, source population manifests and detector-independent reference fixtures.

## Development status

A detector-independent Python reference implements SI chirp mass, circular Kepler GW frequency, quadrupole frequency evolution, and fixed-redshift observer-frame transformations.

An explicit reference-amplitude power law complements the circular-binary reference.

## Technology

Rust-first production on Linux; independent C++20 scientific and CUDA/ROCm backends where justified. Python is a reference, notebook/CLI interface or framework-specific adapter, not the sole production engine. PyO3 binds Rust and pybind11 binds C++; common versioned data contracts, parallel CPU and distributed Slurm/HTCondor task design are required from the start. No unconditional CUDA dependency or silent backend fallback.

Implement source-frame waveform and population kernels in Rust; use GW-CPP for validated scientific/GPU backends when beneficial. Python exposes model selection, plots and reference equations.

## Dependencies

| Repository | Integration role |
| --- | --- |
| [GW-Core](https://github.com/guillaumeboileaupro/GW-Core) | Planned required integration dependency |

## Development

```bash
python3 scripts/check_specification.py
python3 -m pip install -r requirements-test.txt -e .
python3 -m unittest discover -s tests -v
```

- [Requirements](SPECIFICATIONS.md)
- [Architecture](ARCHITECTURE.md)
- [Development plan](DEV_PLAN.md)
- [Tasks](TODO.md)
- [Validation](docs/VALIDATION.md)
- [User workflows](docs/USER_EXPERIENCE.md)
- [Notebook interface](docs/NOTEBOOK_INTERFACE.md)

## Licence

GPL-3.0-only. See [LICENSE](LICENSE).
