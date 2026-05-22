# Research: `sources/base-system/bash/tests/new-exp1.sub`

## Purpose
Auxiliary Bash fixture/subtest script used by a parent .tests file to isolate a parser/expansion behavior.

## Important Symbols / Config
- `basename`: `new-exp1.sub`
- `extension`: `.sub`
- `encoding`: `ascii`
- `shebang`: `(none)`
- `referenced test assets`: (none explicit)
- `declared variables (sample)`: `FN=${TMPDIR}/bashtest-$$`, `foo=`
- `declared functions (sample)`: `expect()`

## Dependencies
- Bash test harness runtime in `sources/base-system/bash/tests`

## Integration Role
- Invoked by parent `.tests` scripts to keep targeted edge-case scenarios isolated and reusable.

## Risks
- Behavior depends on exact Bash version and test harness conventions.

## Study Notes
- File stats: `907` bytes, `29` lines, detected type `ASCII text`.
- Decode path: `utf-8`; non-ASCII character count: `0`.
- Representative variable assignments: `FN=${TMPDIR}/bashtest-$$` | `foo=`
- Function declarations seen: `expect()`
- Keyword density hints: test:4, for:1
