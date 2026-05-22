# Research: sources/arch-packaging/archinstall/.github/workflows/mypy.yaml

## Purpose
Executes static type checking with MyPy on pushes and pull requests.

## Important Symbols / Config
- Trigger: `on: [push, pull_request]`.
- Job: `mypy` using Arch container.
- Setup mirrors lint workflows:
  - Pacman key init/keyring refresh/system update.
  - Install `python-pip`, `python-pyparted`, `pkgconfig`, `gcc`.
  - Upgrade `pip` and install `.[dev]` extras.
- Verification and execution:
  - `python --version`, `mypy --version`.
  - `mypy --config-file pyproject.toml`.

## Dependencies
- Type-check config and include/exclude rules in `pyproject.toml`.
- Dev extras must include MyPy and plugins/stubs needed by project.

## Integration Role
Ensures type consistency before merges, complementing style and unit-test jobs.

## Risks
- Rolling package updates can alter dependency typing behavior unexpectedly.
- `--break-system-packages` weakens strict environment isolation.

## Study Notes
- Explicit config-file usage prevents accidental fallback to default MyPy behavior.
