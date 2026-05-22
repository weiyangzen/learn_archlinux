# Research: sources/arch-packaging/archinstall/docs/README.md

## Purpose
Contributor-facing quickstart for building documentation locally.

## Important symbols/config
- Declares required packages: `sphinx-doc` and `sphinx-rtd-theme`.
- Recommends install command: `pip install -U sphinx sphinx-rtd-theme`.
- Build instruction: run `make html` from `archinstall/docs`.
- Output path: `_build/html/index.html`.

## Dependencies
- Python environment with Sphinx and RTD theme.
- `make` + docs Makefile in same directory.

## Integration role
Bridges onboarding to actual build pipeline (`docs/Makefile` + `docs/conf.py`). It is the human entry point for docs maintenance and preview.

## Risks
- Dependency naming mixes distro package style (`sphinx-doc`) and pip package naming; may confuse some users.
- No version pinning guidance; reproducibility can vary as Sphinx/theme versions change.

## Study notes
- Keep this synchronized with `conf.py` extensions/theme to avoid setup drift.
- Consider adding troubleshooting notes if build breakage frequency rises.
