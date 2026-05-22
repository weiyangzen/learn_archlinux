# Research: `sources/base-system/bash/tests/printf.right`

## Purpose
Expected output baseline consumed by test harness diff checks for deterministic regression validation.

## Important Symbols / Config
- `basename`: `printf.right`
- `extension`: `.right`
- `encoding`: `ascii`
- `shebang`: `(none)`
- `referenced test assets`: `./printf.tests`, `./printf1.sub`, `./printf3.sub`
- `declared variables (sample)`: `VAR=[]`, `VAR=[X]`, `VAR=[]`, `VAR=[X]`, `VAR=[]`, `VAR=[X]`
- `declared functions (sample)`: (none obvious)

## Dependencies
- Bash/POSIX built-in `printf` semantics

## Integration Role
- Compared against actual stdout/stderr snapshots to detect regressions in behavior and diagnostics.

## Risks
- Golden-output fragility: harmless message formatting changes can break tests.

## Study Notes
- File stats: `5508` bytes, `392` lines, detected type `ASCII text`.
- Decode path: `utf-8`; non-ASCII character count: `0`.
- Representative variable assignments: `VAR=[]` | `VAR=[X]` | `VAR=[]` | `VAR=[X]` ...
- Keyword density hints: printf:37, local:1, time:7, for:2
