# Research: sources/arch-packaging/devtools/test/fixture/version/setup/pypi.io/nvchecker.assert.toml

## Purpose
This TOML file is a compact nvchecker assertion fixture declaring that `python-pyaml` should resolve versions from PyPI project `pyaml`.

## Important Symbols and Config
- Table key: `[python-pyaml]`
- `source = "pypi"`
- `pypi = "pyaml"`

## Dependencies
- Depends on nvchecker-compatible schema for package source declarations.
- Semantically paired with sibling `PKGBUILD` fixture where `pkgname` is `python-pyaml` and source archive path uses `pyaml`.

## Integration Role
- Provides expected source-resolution configuration for test logic validating version lookup behavior for PyPI-backed Arch package metadata.
- Acts as a declarative assertion target that tooling can compare against parsed package fixtures.

## Risks
- Extremely compact fixture can hide edge cases (alternate package names, normalization, prerelease filtering).
- If upstream naming conventions change, this fixture may no longer represent real-world mapping patterns.

## Study Notes
- Core mapping being tested: Arch package name (`python-pyaml`) differs from upstream PyPI name (`pyaml`).
- This is a classic fixture for verifying alias/translation behavior in version automation.
