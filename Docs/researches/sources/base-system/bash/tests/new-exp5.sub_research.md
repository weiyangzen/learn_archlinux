# Research: `sources/base-system/bash/tests/new-exp5.sub`

## Purpose
Auxiliary Bash fixture/subtest script used by a parent .tests file to isolate a parser/expansion behavior.

## Important Symbols / Config
- `basename`: `new-exp5.sub`
- `extension`: `.sub`
- `encoding`: `ascii`
- `shebang`: `(none)`
- `referenced test assets`: (none explicit)
- `declared variables (sample)`: `x=(one two)`, `x=(one)`, `x=(0 1 2 3 4 5 6 7 8 9)`, `a=0123456789`, `oIFS="$IFS"`, `IFS=$'\n'`
- `declared functions (sample)`: (none obvious)

## Dependencies
- Bash test harness runtime in `sources/base-system/bash/tests`

## Integration Role
- Invoked by parent `.tests` scripts to keep targeted edge-case scenarios isolated and reusable.

## Risks
- Behavior depends on exact Bash version and test harness conventions.

## Study Notes
- File stats: `1232` bytes, `53` lines, detected type `ASCII text`.
- Decode path: `utf-8`; non-ASCII character count: `0`.
- Key shell option lines: `set -- ${x[@]}`
- Representative variable assignments: `x=(one two)` | `x=(one)` | `x=(0 1 2 3 4 5 6 7 8 9)` | `a=0123456789` ...
- Keyword density hints: set:1, for:1
