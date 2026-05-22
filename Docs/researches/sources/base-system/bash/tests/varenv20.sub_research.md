# Research: sources/base-system/bash/tests/varenv20.sub

## Purpose
Minimal test for collisions between temporary environment variable names and `local` variables of the same name.

## Important symbols/config
- Case 1: `f() { local v=x; local -p; }` called via `v=t f`.
- Case 2: `f() { local v; declare -p v; }` called via `v=t f`.
- Case 3: `f() { local v=x; unset v; declare -p v; }` with both direct and env-prefixed invocation.

## Dependencies
- Bash `local`, `declare -p`, function temp environment assignment.

## Integration role
Guards correct scope resolution when a temp env assignment (`v=t`) is present and function introduces/removes a local variable with same identifier.

## Risks
- Very compact test; interpretation depends on exact `declare` output formatting.

## Study notes
- Key question: does `local v` shadow and isolate temp env `v`, especially after `unset v`?
