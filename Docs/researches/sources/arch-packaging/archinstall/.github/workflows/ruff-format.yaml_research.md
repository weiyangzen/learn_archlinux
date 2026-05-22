# Research: sources/arch-packaging/archinstall/.github/workflows/ruff-format.yaml

## Purpose
Checks Python formatting compliance using Ruff formatter in diff mode.

## Important Symbols / Config
- Trigger: `on: [push, pull_request]`.
- Job: `ruff_format_check` on `ubuntu-latest`.
- Steps:
  - Checkout via pinned `actions/checkout`.
  - Install Ruff via pinned `astral-sh/ruff-action`.
  - Run `ruff format --diff`.

## Dependencies
- Ruff configuration in project metadata (if defined).
- Compatible Python source files in repository.

## Integration Role
Provides fast, deterministic formatting gate separate from functional tests.

## Risks
- `--diff` reports differences but does not auto-fix; contributors must format locally.

## Study Notes
- Unlike many other workflows, this one does not run inside Arch container, reducing setup overhead.
