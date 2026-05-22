# Research: sources/arch-packaging/archinstall/.github/workflows/flake8.yaml

## Purpose
Runs Flake8 lint checks for Python style/quality on pushes and pull requests.

## Important Symbols / Config
- Trigger: `on: [push, pull_request]`.
- Job: `flake8` in `archlinux/archlinux:latest` container.
- Environment prep:
  - Initializes pacman keys and updates keyring.
  - Upgrades system packages and installs `python-pip`, `python-pyparted`, `pkgconfig`, `gcc`.
- Python setup:
  - `pip install --upgrade pip` (with `--break-system-packages`).
  - `pip install .[dev]` to pull tool versions from project metadata.
- Validation commands:
  - `python --version`, `flake8 --version`, then `flake8`.

## Dependencies
- `pyproject.toml`/packaging metadata for `[dev]` extras.
- Native/build packages (`gcc`, `pkgconfig`) for some Python dependencies.
- Arch package mirrors and PyPI reachability.

## Integration Role
Acts as style gate for Python source consistency using project-defined dev dependency versions.

## Risks
- `--break-system-packages` may mask environment isolation issues.
- Rolling container + `-Syyu` can cause nondeterministic behavior over time.

## Study Notes
- This workflow intentionally aligns linter version with project extras instead of pinning directly in workflow.
