# Research: sources/base-system/bash/tests/varenv5.sub

## Purpose
Checks `declare` combinations for readonly globals created inside functions, including associative and indexed array forms.

## Important symbols/config
- `foobar` function 1: `declare -rgA FOOBAR=([foo]=bar)` then `declare -p`.
- Function removed/redefined.
- `foobar` function 2: `declare -rga FOOBAR2=([foo]=bar)` then `declare -p`.
- Global probes: `declare -p FOOBAR` / `FOOBAR2` after calls.

## Dependencies
- Bash attribute flags `-r`, `-g`, `-A`, `-a`.

## Integration role
Regression coverage for parser/runtime acceptance of combined declaration flags and global visibility of resulting readonly arrays.

## Risks
- `FOOBAR2` indexed-array assignment with `[foo]=bar` is atypical and can expose parsing edge behavior.

## Study notes
- Useful for verifying attribute canonicalization output from `declare -p`.
