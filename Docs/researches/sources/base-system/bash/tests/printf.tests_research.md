# Research: `sources/base-system/bash/tests/printf.tests`

## Purpose
Primary Bash test driver script; orchestrates assertions and often invokes companion .sub fixtures or compares with .right expectations.

## Important Symbols / Config
- `basename`: `printf.tests`
- `extension`: `.tests`
- `encoding`: `ascii`
- `shebang`: `(none)`
- `referenced test assets`: `./printf1.sub`, `./printf2.sub`, `./printf3.sub`, `./printf4.sub`, `./printf5.sub`, `./printf6.sub`, `./printf7.sub`, `printf.tests`
- `declared variables (sample)`: `LC_ALL=C`, `LC_NUMERIC=C`, `TMPF=$TMPDIR/printf-oflow-$RANDOM`, `S="a'b"`, `S1="${S@Q}"`, `T=';ls'`
- `declared functions (sample)`: `printf_overflow ()`

## Dependencies
- Bash/POSIX built-in `printf` semantics

## Integration Role
- Top-level suite entry executed by Bash test runner during parser/expansion conformance checks.
- Consumes companion fixtures: `./printf1.sub`, `./printf2.sub`, `./printf3.sub`, `./printf4.sub`, `./printf5.sub`, `./printf6.sub`, `./printf7.sub`, `printf.tests`

## Risks
- Behavior depends on exact Bash version and test harness conventions.

## Study Notes
- File stats: `9040` bytes, `398` lines, detected type `ASCII text`.
- Decode path: `utf-8`; non-ASCII character count: `0`.
- Key shell option lines: `shopt -s nullglob extglob`
- Representative variable assignments: `LC_ALL=C` | `LC_NUMERIC=C` | `TMPF=$TMPDIR/printf-oflow-$RANDOM` | `S="a'b"` ...
- Function declarations seen: `printf_overflow ()`
- Keyword density hints: LC_ALL:1, printf:182, local:1, shopt:1, test:8, for:7, until:1
