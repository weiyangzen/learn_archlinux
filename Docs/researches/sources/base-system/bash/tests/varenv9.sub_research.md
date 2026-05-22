# Research: sources/base-system/bash/tests/varenv9.sub

## Purpose
Covers `readonly` behavior for local vs global scalar/array variables across four focused scenarios.

## Important symbols/config
- `o1`: local scalars then `readonly` assignment.
- `o2`: direct `readonly` globals.
- `o3`: local variables converted to arrays through `readonly i3=($1)` / `j3=(1 2 3)`.
- `o4`: global arrays set via `readonly`.
- Post-call `declare -p` after each case; unsets between cases.

## Dependencies
- Bash `readonly`, `local`, array assignment syntax.

## Integration role
Ensures readonly operations target correct scope and preserve intended type (scalar vs array).

## Risks
- Conversion from scalar placeholder to array via `readonly` is subtle and version-sensitive.

## Study notes
- The four-case structure is a compact matrix: local/global crossed with scalar/array.
