# Research: sources/base-system/bash/examples/shellmath/faster_e_demo.sh

## Purpose
Demonstrates computing Euler's number `e` with shellmath using the optimized no-subshell return-value flow.

## Important symbols/config
- `source shellmath.sh`
- Enables optimized mode globally: `__shellmath_isOptimized=${__shellmath_true}`.
- Optional `-t` flag to wrap algorithm with `time`.
- Core routine: `run_algorithm()` accumulates Maclaurin series terms via `_shellmath_divide` and `_shellmath_add`.

## Dependencies
- Hard dependency on `shellmath.sh` internals (`__shellmath_true`, arithmetic APIs, `_shellmath_getReturnValue`).
- Uses shell builtins and `time` keyword.

## Integration role
- Performance-focused reference client for library users.
- Contrasts with `slower_e_demo.sh` to show practical benefit of optimized return storage.

## Risks
- Global optimization flag may affect behavior if sourced into larger scripts without isolation.
- Uses iterative recurrence; precision constrained by shellmath internal precision limits.

## Study notes
- Good minimal template for high-frequency arithmetic loops in Bash where subshell overhead dominates.
