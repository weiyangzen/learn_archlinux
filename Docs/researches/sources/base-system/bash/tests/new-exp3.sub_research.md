# Research: `sources/base-system/bash/tests/new-exp3.sub`

## Purpose
Auxiliary Bash fixture/subtest script used by a parent .tests file to isolate a parser/expansion behavior.

## Important Symbols / Config
- `basename`: `new-exp3.sub`
- `extension`: `.sub`
- `encoding`: `ascii`
- `shebang`: `(none)`
- `referenced test assets`: (none explicit)
- `declared variables (sample)`: `_QUANTITY=`, `_QUOTA=`, `_QUOTE=`, `_QUILL=`, `_QUEST=`, `_QUART=`
- `declared functions (sample)`: (none obvious)

## Dependencies
- Bash test harness runtime in `sources/base-system/bash/tests`

## Integration Role
- Invoked by parent `.tests` scripts to keep targeted edge-case scenarios isolated and reusable.

## Risks
- Behavior depends on exact Bash version and test harness conventions.

## Study Notes
- File stats: `989` bytes, `43` lines, detected type `ASCII text`.
- Decode path: `utf-8`; non-ASCII character count: `0`.
- Key shell option lines: `set a b c d e f g h i j k l m n o p`
- Representative variable assignments: `_QUANTITY=` | `_QUOTA=` | `_QUOTE=` | `_QUILL=` ...
- Keyword density hints: set:1, for:1
