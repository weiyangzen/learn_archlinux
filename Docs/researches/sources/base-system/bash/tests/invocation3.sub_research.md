# Research: sources/base-system/bash/tests/invocation3.sub

## Purpose
Focused subtest script used by its companion tests file to isolate a specific parser/expansion/runtime edge case.

## File Profile
- Path: sources/base-system/bash/tests/invocation3.sub
- Type: ASCII text
- Size: 424 bytes
- Line count: 25

## Important Symbols / Configuration
- Declared functions: (none declared)
- Notable assignments / env toggles:
  - 7:SCRIPT=$TMPDIR/pretty-print-$$

## Dependencies & Calls
  - 9:cat >$SCRIPT <<\EOF
  - 12:	select var in a b c; { echo $REPLY; } <<<a
  - 22:${THIS_SH} --pretty-print $SCRIPT

## Integration Role
Provides scenario-level coverage called from a parent tests file; often used for historical bug reproductions and parser corner cases.

## Risks
- Uses temp directories/files; stale artifacts or permissions can produce non-deterministic failures.
- Here-doc/here-string parsing cases are brittle; small parser changes may alter warnings and syntax-error boundaries.

## Study Notes
- Opening context (first lines):
```text
    : ${THIS_SH:=./bash} ${TMPDIR:=/tmp}
    
    # start at tests for pretty-print mode
    # so far these are cases that aren't handled by the printing code anywhere
```
- Suggested follow-up: run the owning tests with its paired right file to verify ordering-sensitive diagnostics and option side effects.
