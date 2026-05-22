# Research: sources/base-system/bash/tests/varenv3.sub

## Purpose
Validates `IFS`/`read` behavior with process substitution, nested functions, and dynamic `IFS` overriding.

## Important symbols/config
- Saves original `IFS` as `oifs`.
- `inner`: emits `a/b/c/d` and exits.
- `outer`: `IFS=/ read m v k a < <(IFS=$oifs inner)` and echoes colon-joined result.
- Additional reads from `< <(outer)` using loop and direct assignment with `IFS=:`.

## Dependencies
- Bash process substitution `< <(...)`, `read`, `IFS` scoping.

## Integration role
Ensures lexical/scoped `IFS` changes do not leak and field splitting remains deterministic through nested process substitutions.

## Risks
- Depends on process-substitution support from OS/shell build.
- `exit 0` in `inner` is intentional but can obscure debugging if reused elsewhere.

## Study notes
- Key assertion is transformed output field mapping (`$m:$v:$k:$a`, then recomposed reads).
