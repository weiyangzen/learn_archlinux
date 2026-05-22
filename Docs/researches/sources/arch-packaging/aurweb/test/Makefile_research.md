# Research: sources/arch-packaging/aurweb/test/Makefile

## Purpose
Defines local test orchestration for the `test/` subtree, combining legacy sharness suites and pytest coverage runs.

## Important Symbols / Config
- `T = $(sort $(wildcard *.t))`: discovers all sharness test scripts.
- `check: sh pytest`: canonical combined target.
- `pytest` target runs `coverage run --append /usr/bin/pytest test` from project root.
- `sh` target uses `prove .` when available, otherwise executes each `*.t` script directly.
- `coverage` target emits CLI and XML reports scoped to `aurweb/*`.
- `MAKEFLAGS = -j1`: serial execution to avoid concurrency side effects.

## Dependencies
- External tooling: `coverage`, `pytest`, optional `prove`.
- Depends on test scripts generated/maintained in `test/*.t` and Python suites under `test/`.

## Integration Role
Acts as the high-level test entrypoint used by developers/CI for this folder, with deterministic sequencing of sharness then pytest.

## Risks
- Hardcoded `/usr/bin/pytest` may break in non-standard Python environments.
- Serial mode improves stability but increases runtime.

## Study Notes
- Comment explicitly enforces sharness after pytest in `check` flow.
- `clean` removes `test-results/` and root `.coverage` side effects.
