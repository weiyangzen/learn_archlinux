# Research: `sources/base-system/bash/tests/new-exp8.sub`

## Purpose
Auxiliary Bash fixture/subtest script used by a parent .tests file to isolate a parser/expansion behavior.

## Important Symbols / Config
- `basename`: `new-exp8.sub`
- `extension`: `.sub`
- `encoding`: `ascii`
- `shebang`: `(none)`
- `referenced test assets`: (none explicit)
- `declared variables (sample)`: `pat1='str'`, `pat2='[^;]'`, `pat3='[[:alnum:]_]'`, `pat4='[[:alnum:]][[fu]b'`, `pat5='?tr'`, `pat6='?tr\'`
- `declared functions (sample)`: (none obvious)

## Dependencies
- Bash test harness runtime in `sources/base-system/bash/tests`

## Integration Role
- Invoked by parent `.tests` scripts to keep targeted edge-case scenarios isolated and reusable.

## Risks
- Behavior depends on exact Bash version and test harness conventions.

## Study Notes
- File stats: `2452` bytes, `129` lines, detected type `ASCII text`.
- Decode path: `utf-8`; non-ASCII character count: `0`.
- Key shell option lines: `shopt -s nocasematch`
- Representative variable assignments: `pat1='str'` | `pat2='[^;]'` | `pat3='[[:alnum:]_]'` | `pat4='[[:alnum:]][[fu]b'` ...
- Keyword density hints: LC_ALL:2, LANG:1, declare:4, export:1, shopt:1, for:3
