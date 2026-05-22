# Research: `sources/base-system/bash/tests/new-exp14.sub`

## Purpose
Auxiliary Bash fixture/subtest script used by a parent .tests file to isolate a parser/expansion behavior.

## Important Symbols / Config
- `basename`: `new-exp14.sub`
- `extension`: `.sub`
- `encoding`: `ascii`
- `shebang`: `(none)`
- `referenced test assets`: (none explicit)
- `declared variables (sample)`: `foo=string`, `bar='value with spaces'`, `foo=( zero one two three )`, `foo=( 'zero z' 'one o' 'two t' 'three t' )`
- `declared functions (sample)`: (none obvious)

## Dependencies
- Bash test harness runtime in `sources/base-system/bash/tests`

## Integration Role
- Invoked by parent `.tests` scripts to keep targeted edge-case scenarios isolated and reusable.

## Risks
- Behavior depends on exact Bash version and test harness conventions.

## Study Notes
- File stats: `1114` bytes, `36` lines, detected type `ASCII text`.
- Decode path: `utf-8`; non-ASCII character count: `0`.
- Key shell option lines: `set -- 'a b' 'c d' 'e f'`
- Representative variable assignments: `foo=string` | `bar='value with spaces'` | `foo=( zero one two three )` | `foo=( 'zero z' 'one o' 'two t' 'three t' )`
- Keyword density hints: set:1, test:1, for:2
