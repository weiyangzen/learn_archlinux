# Research: `sources/base-system/bash/tests/new-exp4.sub`

## Purpose
Auxiliary Bash fixture/subtest script used by a parent .tests file to isolate a parser/expansion behavior.

## Important Symbols / Config
- `basename`: `new-exp4.sub`
- `extension`: `.sub`
- `encoding`: `ascii`
- `shebang`: `(none)`
- `referenced test assets`: (none explicit)
- `declared variables (sample)`: `arrayA=("A" "B" "C")`, `arrayB=(  ${arrayA[*]}  )`, `arrayB=( "${arrayA[*]}" )`, `arrayB=(  ${arrayA[@]}  )`, `arrayB=( "${arrayA[@]}" )`, `xx="arrayA[*]"`
- `declared functions (sample)`: (none obvious)

## Dependencies
- Bash test harness runtime in `sources/base-system/bash/tests`

## Integration Role
- Invoked by parent `.tests` scripts to keep targeted edge-case scenarios isolated and reusable.

## Risks
- Behavior depends on exact Bash version and test harness conventions.

## Study Notes
- File stats: `1494` bytes, `43` lines, detected type `ASCII text`.
- Decode path: `utf-8`; non-ASCII character count: `0`.
- Representative variable assignments: `arrayA=("A" "B" "C")` | `arrayB=(  ${arrayA[*]}  )` | `arrayB=( "${arrayA[*]}" )` | `arrayB=(  ${arrayA[@]}  )` ...
- Keyword density hints: for:1
