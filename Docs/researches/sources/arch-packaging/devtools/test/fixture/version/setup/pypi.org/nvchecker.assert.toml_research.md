# Research: sources/arch-packaging/devtools/test/fixture/version/setup/pypi.org/nvchecker.assert.toml

## Purpose
Assertion fixture declaring expected nvchecker configuration for the paired `PKGBUILD`: package `python-bleach` should be tracked via PyPI project `bleach`.

## Important Symbols / Config
- TOML table: `[python-bleach]`
- `source = "pypi"`
- `pypi = "bleach"`

## Dependencies
- Depends conceptually on the paired fixture `PKGBUILD` in the same directory that references PyPI bleach release tarballs.
- Consumed by test harness/assertion logic validating generated or inferred nvchecker setup.

## Integration Role
- Canonical expected output/spec for version-source detection tests in `devtools` fixture suite.
- Provides a compact oracle to ensure tooling maps Arch package naming (`python-bleach`) to upstream PyPI identifier (`bleach`).

## Risks
- Very small surface area; the main risk is drift if package rename or source strategy changes in fixture `PKGBUILD` without synchronized assertion updates.
- If nvchecker schema expectations evolve, this fixture may fail tests until updated.

## Study Notes
- Demonstrates the minimal nvchecker shape for PyPI-based tracking.
- Highlights common Arch Python package naming divergence from upstream project name.
