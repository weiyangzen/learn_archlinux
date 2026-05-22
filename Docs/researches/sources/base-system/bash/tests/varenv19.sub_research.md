# Research: sources/base-system/bash/tests/varenv19.sub

## Purpose
Validates attribute inheritance behavior for function-local variables where the same variable name (`x`) is reused across functions with scalar and array assignments.

## Important symbols/config
- `aaa`: `local x='1 2 3'` (scalar).
- `bbb`: `local x; x=(4 5 6)` (array assignment after declaration).
- `ccc`: `local x=(7 8 9)` (direct array local).
- `ddd`: `local -r x='0'` then calls `aaa/bbb/ccc`.
- Final probe `f` defines local array `x`, followed by `declare -p x` globally.

## Dependencies
- Bash `local`, `function` syntax variants, `declare -p`.

## Integration role
Catches regressions where attributes from one scope/function bleed into another, especially when readonly/scalar/array forms all use the same name.

## Risks
- Attribute and type transitions are subtle; failures may only appear under specific parser/runtime versions.
- Global `declare -p x` relies on expected absence/persistence semantics.

## Study notes
- Focus on whether arrayness or readonly state leaks across function boundaries.
- The script intentionally mixes `function name()` and `name()` styles.
