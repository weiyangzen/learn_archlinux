# Research: sources/arch-packaging/packages/archinstall/PKGBUILD

## Purpose
Primary Arch package recipe defining source retrieval, verification, build/check/package steps, dependencies, and metadata for `archinstall`.

## Important symbols/config
- Identity: `pkgname=archinstall`, `pkgver=4.3`, `pkgrel=1`
- Source/signature pair from upstream GitHub release; `sha512sums` and `b2sums` provided (`.sig` checksums skipped)
- Signature trust: `validpgpkeys=('8AA2213C8464C82D879C8127D4B58E897A929F2E')`
- Build stack: `python -m build --wheel --no-isolation`
- Docs artifact: `make man -C docs`, installed to `usr/share/man/man1/archinstall.1`
- QA check: `ruff check` in `check()`; `pylint` invocation present but commented out
- Runtime deps include core install tooling plus Python libs (`python-pydantic`, `python-pyparted`, `python-textual`, etc.)

## Dependencies
- Build-time: Python packaging tools, Sphinx theme/tooling, lint tools (`ruff`, optional pylint stack)
- Runtime: disk/filesystem tooling, crypto stack, Python runtime modules, system utilities

## Integration role
Single source of truth for package build behavior; `.SRCINFO` is derived from this and repository automation relies on both being consistent.

## Risks
- Missing or stale checksum/key updates block builds when upstream releases change.
- `--no-isolation` build path relies on host build environment consistency.
- Commented-out pylint reduces static analysis coverage vs originally intended checks.
- Large runtime dependency surface can increase break probability during ecosystem updates.

## Study notes
Recipe intentionally builds wheel + man page and ships both. `provides=(python-archinstall)` supports transition/compat naming at dependency level.
