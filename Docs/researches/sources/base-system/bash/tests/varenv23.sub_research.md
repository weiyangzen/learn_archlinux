# Research: sources/base-system/bash/tests/varenv23.sub

## Purpose
Compares assignment-prefix semantics for `declare/local` versus `readonly/export` patterns in and out of POSIX mode, with local/global variable interactions.

## Important symbols/config
- Global setup: `x=4 declare -r x`, `y=5 readonly y`.
- Function pairs using `local -r` and `declare -r` under default and `set -o posix`.
- Later forms: `local a; a=3 readonly a`, and `a=3 readonly a` without local.
- Final cases with globals `c`, `b` and functions mutating via `readonly` / `declare -r`.

## Dependencies
- Bash `local`, `declare`, `readonly`, POSIX mode toggling.

## Integration role
High-value conformance/regression test around subtle POSIX interpretation boundaries and scope propagation.

## Risks
- Script intentionally makes names unusable after readonly (`# can't use ...`); order-sensitive.
- Behavior varies historically; false positives likely if surrounding harness environment differs.

## Study notes
- The comments define expected semantic contracts; use them as assertion intent map.
- Validate that local changes do not leak to caller even in POSIX mode.
