# Research: sources/arch-packaging/archinstall/.github/workflows/pylint.yaml

## Purpose
Runs Pylint across the repository for code quality and convention checks.

## Important Symbols / Config
- Trigger: `on: [push, pull_request]`.
- Job `pylint` in Arch container.
- Setup:
  - Pacman key/bootstrap and full sync update.
  - Installs Python and build prerequisites.
  - Upgrades pip, installs `.[dev]` (includes Pylint).
- Commands:
  - `python --version`, `pylint --version`.
  - Lint command: `pylint .`.

## Dependencies
- Project lint configuration (likely in `pyproject.toml`/`.pylintrc` if present).
- Dependency installability for full repo import graph.

## Integration Role
Adds broader semantic/static linting beyond Flake8/Ruff checks.

## Risks
- `pylint .` may traverse non-target files if exclusions are not configured.
- Full-system update in CI can introduce transient failures.

## Study Notes
- Shares near-identical bootstrap pattern with other Python quality workflows; this is a refactor candidate into reusable action/composite step.
