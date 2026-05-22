# Research: sources/base-system/bash/tests/jobs6.sub

## Purpose
Focused subtest script used by its companion tests file to isolate a specific parser/expansion/runtime edge case.

## File Profile
- Path: sources/base-system/bash/tests/jobs6.sub
- Type: ASCII text
- Size: 237 bytes
- Line count: 14

## Important Symbols / Configuration
- Declared functions: (none declared)
- Notable assignments / env toggles:
  - 4:child1=$!
  - 8:child2=$!

## Dependencies & Calls
  - 2:set -o monitor

## Integration Role
Provides scenario-level coverage called from a parent tests file; often used for historical bug reproductions and parser corner cases.

## Risks
- Job-control tests are timing and TTY sensitive; failures may be environmental rather than parser regressions.

## Study Notes
- Opening context (first lines):
```text
    # framework to test `wait -f' which forces wait until a job exits
    set -o monitor
    sleep 5 &
    child1=$!
```
- Suggested follow-up: run the owning tests with its paired right file to verify ordering-sensitive diagnostics and option side effects.
