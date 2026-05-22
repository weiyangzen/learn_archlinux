# Research: `sources/base-system/bash/tests/new-exp6.sub`

## Purpose
Auxiliary Bash fixture/subtest script used by a parent .tests file to isolate a parser/expansion behavior.

## Important Symbols / Config
- `basename`: `new-exp6.sub`
- `extension`: `.sub`
- `encoding`: `ascii`
- `shebang`: `(none)`
- `referenced test assets`: (none explicit)
- `declared variables (sample)`: `str='12'`, `snul=$'\177'`, `A=""`, `B="${A:0}"`
- `declared functions (sample)`: (none obvious)

## Dependencies
- Bash test harness runtime in `sources/base-system/bash/tests`

## Integration Role
- Invoked by parent `.tests` scripts to keep targeted edge-case scenarios isolated and reusable.

## Risks
- Behavior depends on exact Bash version and test harness conventions.

## Study Notes
- File stats: `1081` bytes, `42` lines, detected type `ASCII text`.
- Decode path: `utf-8`; non-ASCII character count: `0`.
- Representative variable assignments: `str='12'` | `snul=$'\177'` | `A=""` | `B="${A:0}"`
- Keyword density hints: test:1, for:1
