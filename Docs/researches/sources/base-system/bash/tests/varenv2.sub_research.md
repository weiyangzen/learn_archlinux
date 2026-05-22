# Research: sources/base-system/bash/tests/varenv2.sub

## Purpose
Tests temporary environment assignments before function calls and their interaction with `typeset`/`export`, including non-persistence guarantees.

## Important symbols/config
- `fff`: `typeset i=0 x=10`, then `export x`, `printenv x`.
- `fff2`: reads and exports existing `x`.
- `fff3`: `typeset ... x="${x-10}"` with prefixed assignment before call.
- `fff4`: separates declaration and default assignment.
- `fff5`: `z=y typeset z` probes assignment prefix before builtin.
- Calls: `x=10 fff`, `x=1 fff`, `x=4 fff2`, `x=11 fff3`, `x=12 fff4`, `z=42 fff5`.

## Dependencies
- Bash function-scoped `typeset`, environment-prefix assignment rules, `printenv`.

## Integration role
Regression test for POSIX/Bash rule that temporary assignments preceding function invocation should not persist after return even if inner builtins modify/export the variable.

## Risks
- Behavior differs between shells and historic Bash versions; this test is Bash-semantics-specific.
- Uses external `printenv` availability.

## Study notes
- `echo after fff3: x=$x` is the assertion anchor for non-persistence.
- `fff5` checks assignment prefix handling for builtins inside function scope.
