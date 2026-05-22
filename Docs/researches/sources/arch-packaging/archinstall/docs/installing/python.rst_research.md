# Research: sources/arch-packaging/archinstall/docs/installing/python.rst

## Purpose
This document explains distribution and installation channels for Archinstall as a Python library and CLI tool: Arch Linux repositories, PyPI, and direct source-based installation.

## Important Symbols And Config
- Section anchors:
  - `.. _installing.python:`
  - `.. _installing.python.manual:`
- Official package paths:
  - `pacman -S archinstall` installs script + library.
  - `python-archinstall` package installs library-only variant.
- PyPI path:
  - `pip install archinstall`.
- Source install path:
  - `git clone https://github.com/archlinux/archinstall`
  - local import mode (`import archinstall`) or wheel build/install:
    - `python -m build .`
    - `python -m installer dist/*.whl`

## Dependencies
- System package manager route: Arch official repositories/pacman.
- Python ecosystem route: `pip`, plus PyPA `build` and `installer` for wheel-based install.
- Source route dependency: Git checkout of upstream repository.

## Integration Role
- Acts as packaging guidance that complements installer usage docs by clarifying how users obtain runtime artifacts in different environments.
- Distinguishes ISO usage (no manual install required) from non-ISO/dev workflows.
- Supports both end-user consumption and developer embedding/import scenarios.

## Risks And Caveats
- Multiple install channels can create version skew between system package and PyPI/source install.
- `pip install` in unmanaged environments can conflict with distro-managed Python packages.
- Manual source import path is simple but can hide missing runtime dependencies until execution time.

## Study Notes
- Prefer pacman-based installation on Arch systems to align with distro dependency resolution.
- For reproducible development environments, use wheel build/install steps rather than ad-hoc path imports.
- This file is intentionally short; deeper packaging constraints are likely documented in `pyproject.toml` and packaging metadata docs.
