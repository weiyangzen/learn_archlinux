# Research: `sources/base-system/bash/tests/new-exp12.sub`

## Purpose
Auxiliary Bash fixture/subtest script used by a parent .tests file to isolate a parser/expansion behavior.

## Important Symbols / Config
- `basename`: `new-exp12.sub`
- `extension`: `.sub`
- `encoding`: `ascii`
- `shebang`: `(none)`
- `referenced test assets`: (none explicit)
- `declared variables (sample)`: `array_1=("PASS")`, `array_2=("1 foo" "2 foo")`
- `declared functions (sample)`: `unsafe_fn ()`, `safe_fn ()`

## Dependencies
- Bash/POSIX built-in `printf` semantics

## Integration Role
- Invoked by parent `.tests` scripts to keep targeted edge-case scenarios isolated and reusable.

## Risks
- Behavior depends on exact Bash version and test harness conventions.

## Study Notes
- File stats: `1170` bytes, `40` lines, detected type `ASCII text`.
- Decode path: `utf-8`; non-ASCII character count: `0`.
- Representative variable assignments: `array_1=("PASS")` | `array_2=("1 foo" "2 foo")`
- Function declarations seen: `unsafe_fn ()` | `safe_fn ()`
- Keyword density hints: printf:4, local:4, for:2
