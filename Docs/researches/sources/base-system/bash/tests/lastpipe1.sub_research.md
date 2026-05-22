# Research: sources/base-system/bash/tests/lastpipe1.sub

## Purpose
Focused subtest script used by its companion tests file to isolate a specific parser/expansion/runtime edge case.

## File Profile
- Path: sources/base-system/bash/tests/lastpipe1.sub
- Type: ASCII text
- Size: 129 bytes
- Line count: 5

## Important Symbols / Configuration
- Declared functions: (none declared)
- Notable assignments / env toggles:
  - No simple top-level assignments detected in first-pass scan.

## Dependencies & Calls
  - 3:shopt -s lastpipe

## Integration Role
Provides scenario-level coverage called from a parent tests file; often used for historical bug reproductions and parser corner cases.

## Risks
- Primary risk is regression-obscuring coupling: this artifact is consumed by a harness and depends on stable ordering/formatting.

## Study Notes
- Opening context (first lines):
```text
    # with lastpipe set, exit at the end of a pipeline exits
    # the calling shell
    shopt -s lastpipe
    exit 142 | exit 14
```
- Suggested follow-up: run the owning tests with its paired right file to verify ordering-sensitive diagnostics and option side effects.
