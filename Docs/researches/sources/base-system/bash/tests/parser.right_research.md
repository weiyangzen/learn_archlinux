# Research: `sources/base-system/bash/tests/parser.right`

## Purpose
Expected output baseline consumed by test harness diff checks for deterministic regression validation.

## Important Symbols / Config
- `basename`: `parser.right`
- `extension`: `.right`
- `encoding`: `ascii`
- `shebang`: `(none)`
- `referenced test assets`: (none explicit)
- `declared variables (sample)`: (none obvious)
- `declared functions (sample)`: (none obvious)

## Dependencies
- Bash test harness runtime in `sources/base-system/bash/tests`

## Integration Role
- Compared against actual stdout/stderr snapshots to detect regressions in behavior and diagnostics.

## Risks
- Golden-output fragility: harmless message formatting changes can break tests.

## Study Notes
- File stats: `461` bytes, `20` lines, detected type `ASCII text`.
- Decode path: `utf-8`; non-ASCII character count: `0`.
- Keyword density hints: case:2, for:2, while:1
