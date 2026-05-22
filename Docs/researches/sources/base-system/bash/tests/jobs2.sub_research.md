# Research: sources/base-system/bash/tests/jobs2.sub

## Purpose
Focused subtest script used by its companion tests file to isolate a specific parser/expansion/runtime edge case.

## File Profile
- Path: sources/base-system/bash/tests/jobs2.sub
- Type: ASCII text
- Size: 216 bytes
- Line count: 13

## Important Symbols / Configuration
- Declared functions: (none declared)
- Notable assignments / env toggles:
  - 6:pid=$!

## Dependencies & Calls
  - No high-signal invocation lines matched; file is mostly data or expected output.

## Integration Role
Provides scenario-level coverage called from a parent tests file; often used for historical bug reproductions and parser corner cases.

## Risks
- Job-control tests are timing and TTY sensitive; failures may be environmental rather than parser regressions.

## Study Notes
- Opening context (first lines):
```text
    # make sure fg and bg don't work on jobs started without job control,
    # even if they are executed when job control is active
    set +o monitor
    
```
- Suggested follow-up: run the owning tests with its paired right file to verify ordering-sensitive diagnostics and option side effects.
