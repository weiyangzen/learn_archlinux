# Research: sources/arch-packaging/archinstall/archinstall/lib/version.py

- Purpose: Resolve installed `archinstall` package version string.
- Important symbols/config: `get_version()` using `importlib.metadata.version('archinstall')` with broad exception fallback to `'Archinstall version not found'`.
- Dependencies: Python package metadata availability.
- Integration role: Used in CLI `--version`, config stamping, and plugin compatibility checks.
- Risks: Fallback string is non-semver and may break consumers expecting parseable numeric versions.
- Study notes: Tiny module but high fan-out for display and compatibility logic.
