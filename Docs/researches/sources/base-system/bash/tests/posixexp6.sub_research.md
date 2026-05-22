# Research: `sources/base-system/bash/tests/posixexp6.sub`

## Purpose
Auxiliary Bash fixture/subtest script used by a parent .tests file to isolate a parser/expansion behavior.

## Important Symbols / Config
- `basename`: `posixexp6.sub`
- `extension`: `.sub`
- `encoding`: `ascii`
- `shebang`: `(none)`
- `referenced test assets`: (none explicit)
- `declared variables (sample)`: `var=$'\01\02\03\177'`, `bar=${unset:-$var}`, `bar=${unset:-"$var"}`, `foo=${parameter:=$var}`, `foo=${parameter:="$var"}`, `foo="${parameter:=$var}"`
- `declared functions (sample)`: (none obvious)

## Dependencies
- Bash/POSIX built-in `printf` semantics

## Integration Role
- Invoked by parent `.tests` scripts to keep targeted edge-case scenarios isolated and reusable.

## Risks
- Behavior depends on exact Bash version and test harness conventions.

## Study Notes
- File stats: `1425` bytes, `70` lines, detected type `ASCII text`.
- Decode path: `utf-8`; non-ASCII character count: `0`.
- Key shell option lines: `set "  abc  " " def  ghi " "jkl "`
- Representative variable assignments: `var=$'\01\02\03\177'` | `bar=${unset:-$var}` | `bar=${unset:-"$var"}` | `foo=${parameter:=$var}` ...
- Keyword density hints: printf:3, set:1, for:1
