# Research: sources/arch-packaging/archinstall/build_iso.sh

## Purpose
Automates creation of an unofficial Arch ISO embedding the current `archinstall` checkout and installing it on shell startup.

## Important symbols/config
- Strict mode: `set -e`.
- Workspace staging under `/tmp/archlive` and package list file `/tmp/archlive/packages.x86_64`.
- Injected package set includes build/runtime Python tooling (`python-uv`, `python-pyparted`, `python-textual`, etc.).
- `.zprofile` bootstrap runs `uv build` then `uv pip install dist/*.whl --system` and prints informational banner.
- Uses `mkarchiso` with releng profile copy from `/usr/share/archiso/configs/releng`.

## Dependencies
- Requires root-capable environment with `pacman`, `archiso`, `mkarchiso`, and writable `/tmp`.
- Assumes environment variable `GITHUB_SHA` for provenance message.

## Integration role
Developer/test infrastructure for rapid ISO-based validation of branch state outside formal distro release cadence.

## Risks
- Destructively removes `/tmp/archlive` if present.
- Builds against mutable host package state; reproducibility not guaranteed.
- `--break-system-packages` can mask environment hygiene issues.

## Study notes
Script modernizes install path via `uv` (compared with older CI shell snippets using `setup.py`).
