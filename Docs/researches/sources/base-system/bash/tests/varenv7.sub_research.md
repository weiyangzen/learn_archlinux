# Research: sources/base-system/bash/tests/varenv7.sub

## Purpose
Validates `local` type/readonly interactions, temp assignment before `declare -r`, and export-to-local shadow behavior.

## Important symbols/config
- `foo`: starts `local -a myvar=()` then `local -r myvar=0`.
- `foo2`: `local -i myvar=0` then `local -r myvar=1`.
- Global readonly declarations: `outside` array and `outside1` integer.
- Temp assignment cases: `tempenv=foo declare -r tempenv`, `tempvar1=foo declare -r tempvar1`, `tempvar2=bar declare -r tempvar2=qux`.
- Exported `VAR1/VAR2`; function `f` locals shadow exported names and checks `printenv`.

## Dependencies
- Bash `local`, `declare -r/-i/-a`, parameter transformation `${var@A}`, environment export.

## Integration role
Broad regression set for attribute transitions and scope shadowing across readonly/local/export boundaries.

## Risks
- Relies on exact attribute string output from `${var@A}`/`local -p`.
- Variable cleanup has minor typo (`unset -f f` before defining `f`) but harmless.

## Study notes
- Especially useful to detect regressions where exported env values bleed into locals unexpectedly.
