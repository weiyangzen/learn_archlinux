# Research: `sources/base-system/bash/tests/new-exp9.sub`

## Purpose
Auxiliary Bash fixture/subtest script used by a parent .tests file to isolate a parser/expansion behavior.

## Important Symbols / Config
- `basename`: `new-exp9.sub`
- `extension`: `.sub`
- `encoding`: `ascii`
- `shebang`: `(none)`
- `referenced test assets`: (none explicit)
- `declared variables (sample)`: `a=(1 2 3 4 5)`, `b=(a b c d e)`, `c=([0]=10 [2]=20 [4]=40 [8]=80)`, `ref=a`, `tmp="$ref[@]"`, `ref=c`
- `declared functions (sample)`: `indirarray()`

## Dependencies
- Bash/POSIX built-in `printf` semantics

## Integration Role
- Invoked by parent `.tests` scripts to keep targeted edge-case scenarios isolated and reusable.

## Risks
- Behavior depends on exact Bash version and test harness conventions.

## Study Notes
- File stats: `1163` bytes, `44` lines, detected type `ASCII text`.
- Decode path: `utf-8`; non-ASCII character count: `0`.
- Representative variable assignments: `a=(1 2 3 4 5)` | `b=(a b c d e)` | `c=([0]=10 [2]=20 [4]=40 [8]=80)` | `ref=a` ...
- Function declarations seen: `indirarray()`
- Keyword density hints: printf:2, eval:1, local:4, for:1
