# GW-Sources

Detector-independent astrophysical waveform and population model interfaces.

## Scope

Source parameter sets, intrinsic waveform representations, source population manifests and detector-independent reference fixtures.

## Development status

A detector-independent Python reference implements SI chirp mass, circular Kepler GW frequency, quadrupole frequency evolution, and fixed-redshift observer-frame transformations.

An explicit reference-amplitude power law complements the circular-binary reference.

## Technology

Python; optional native kernels. Linux is the target platform. Software releases are distributed through GitHub Releases and applicable Python and Conda package channels.

## Dependencies

| Repository | Integration role |
| --- | --- |
| [GW-Core](https://github.com/guillaumeboileaupro/GW-Core) | Planned required integration dependency |

## Development

```bash
python3 scripts/check_specification.py
PYTHONPATH=src python3 -m unittest discover -s tests -v
```

- [Requirements](SPECIFICATIONS.md)
- [Architecture](ARCHITECTURE.md)
- [Development plan](DEV_PLAN.md)
- [Tasks](TODO.md)
- [Validation](docs/VALIDATION.md)
- [User workflows](docs/USER_EXPERIENCE.md)

## Licence

GPL-3.0-only. See [LICENSE](LICENSE).
