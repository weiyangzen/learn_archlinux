# Research: sources/base-system/bash/tests/varenv6.sub

## Purpose
Tests nameref (`local -n`) bound to caller-local variables and confirms modifications do not affect same-named globals.

## Important symbols/config
- Scalar case: `f` defines local `str=F`, `g str`; `g` uses `local -n ref=$1`, prints and sets `ref=G`.
- Array case: `f` local `arr=(F)`; `g` nameref edits array (`ref=(G)`).
- Globals initialized as `str=OUTSIDE`, `arr=(OUTSIDE)` then printed after function.

## Dependencies
- Bash nameref support (`local -n`), local variable scoping.

## Integration role
Prevents regressions where nameref assignment could escape intended frame and mutate globals.

## Risks
- Requires Bash versions with stable nameref semantics.

## Study notes
- Expected pattern: function prints local value transitions while global remains `OUTSIDE`.
