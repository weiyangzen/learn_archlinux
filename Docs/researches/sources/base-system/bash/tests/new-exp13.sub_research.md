# Research: `sources/base-system/bash/tests/new-exp13.sub`

## Purpose
Auxiliary Bash fixture/subtest script used by a parent .tests file to isolate a parser/expansion behavior.

## Important Symbols / Config
- `basename`: `new-exp13.sub`
- `extension`: `.sub`
- `encoding`: `ascii`
- `shebang`: `(none)`
- `referenced test assets`: (none explicit)
- `declared variables (sample)`: `var=VAR2`, `var=one`, `VAR4=(aaa bbb)`, `varname=VAR4`, `VAR5=(aaa bbb)`, `varname="VAR5[@]"`
- `declared functions (sample)`: (none obvious)

## Dependencies
- Bash test harness runtime in `sources/base-system/bash/tests`

## Integration Role
- Invoked by parent `.tests` scripts to keep targeted edge-case scenarios isolated and reusable.

## Risks
- Behavior depends on exact Bash version and test harness conventions.

## Study Notes
- File stats: `1403` bytes, `72` lines, detected type `ASCII text`.
- Decode path: `utf-8`; non-ASCII character count: `0`.
- Representative variable assignments: `var=VAR2` | `var=one` | `VAR4=(aaa bbb)` | `varname=VAR4` ...
- Keyword density hints: declare:3, for:1
