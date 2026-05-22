# Research: `sources/base-system/bash/tests/new-exp10.sub`

## Purpose
Auxiliary Bash fixture/subtest script used by a parent .tests file to isolate a parser/expansion behavior.

## Important Symbols / Config
- `basename`: `new-exp10.sub`
- `extension`: `.sub`
- `encoding`: `ascii`
- `shebang`: `(none)`
- `referenced test assets`: (none explicit)
- `declared variables (sample)`: `x="ab 'cd' ef"`, `D=' \t\n'`, `E=$' \t\n'`, `v=$'\1\1'`, `A=( "$@" )`, `B=()`
- `declared functions (sample)`: (none obvious)

## Dependencies
- Bash/POSIX built-in `printf` semantics

## Integration Role
- Invoked by parent `.tests` scripts to keep targeted edge-case scenarios isolated and reusable.

## Risks
- Behavior depends on exact Bash version and test harness conventions.

## Study Notes
- File stats: `3166` bytes, `153` lines, detected type `ASCII text`.
- Decode path: `utf-8`; non-ASCII character count: `0`.
- Key shell option lines: `set -- ab 'cd ef' '' gh` | `set -- ab 'cd ef' '' gh` | `set -- 1 2 3 4` | `set -- a b c d e` ...
- Representative variable assignments: `x="ab 'cd' ef"` | `D=' \t\n'` | `E=$' \t\n'` | `v=$'\1\1'` ...
- Keyword density hints: printf:27, declare:11, set:7, for:3
