# Research: sources/base-system/bash/examples/shellmath/slower_e_demo.sh

## Purpose
Reference/demo script computing `e` via Maclaurin series using conventional command substitution for shellmath calls.

## Important symbols/config
- `source shellmath.sh`
- Optional timing flag: `-t`
- Input validation: exactly one non-negative integer `N`
- Core loop in `run_algorithm()`:
  - `term=$(_shellmath_divide ...)`
  - `e=$(_shellmath_add ...)`

## Dependencies
- Depends on shellmath public arithmetic API and return conventions.
- Uses shell `time` keyword for benchmark mode.

## Integration role
- Baseline educational example and performance control against `faster_e_demo.sh`.
- Demonstrates straightforward API usage without optimization internals.

## Risks
- Command substitution introduces substantial overhead in tight loops.
- Precision and correctness remain bounded by shellmath internals.

## Study notes
- Useful for readability and onboarding; less suitable for repeated heavy arithmetic workloads.
