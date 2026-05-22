# Research: sources/arch-packaging/archinstall/.github/workflows/ruff-lint.yaml

## Purpose
Runs Ruff lint checks for quick static code diagnostics on pushes and pull requests.

## Important Symbols / Config
- Trigger: `on: [push, pull_request]`.
- Job `ruff` on `ubuntu-latest`.
- Steps:
  - Pinned checkout action.
  - Pinned `astral-sh/ruff-action` invocation.
- No explicit `run` step is present; lint command relies on ruff-action defaults.

## Dependencies
- `astral-sh/ruff-action` default behavior and repository Ruff config.

## Integration Role
Adds lightweight lint feedback layer with minimal workflow complexity.

## Risks
- Implicit default command can be less transparent than explicit `ruff check` invocation.
- Future action default changes could alter lint scope/behavior.

## Study Notes
- Pinning action commit mitigates some supply-chain risk but does not remove hidden-default semantics risk.
