# Research: sources/base-system/bash/tests/ifs1.sub

## Purpose
Focused subtest script used by its companion tests file to isolate a specific parser/expansion/runtime edge case.

## File Profile
- Path: sources/base-system/bash/tests/ifs1.sub
- Type: ASCII text
- Size: 187 bytes
- Line count: 14

## Important Symbols / Configuration
- Declared functions: (none declared)
- Notable assignments / env toggles:
  - 2:dir=bashtest-$$
  - 8:IFS='?*[]'

## Dependencies & Calls
  - No high-signal invocation lines matched; file is mostly data or expected output.

## Integration Role
Provides scenario-level coverage called from a parent tests file; often used for historical bug reproductions and parser corner cases.

## Risks
- Uses temp directories/files; stale artifacts or permissions can produce non-deterministic failures.

## Study Notes
- Opening context (first lines):
```text
    : ${TMPDIR:=/tmp}
    dir=bashtest-$$
    
    mkdir $TMPDIR/$dir || exit 1
```
- Suggested follow-up: run the owning tests with its paired right file to verify ordering-sensitive diagnostics and option side effects.
