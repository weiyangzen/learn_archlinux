# Research: sources/base-system/bash/tests/lastpipe3.sub

## Purpose
Focused subtest script used by its companion tests file to isolate a specific parser/expansion/runtime edge case.

## File Profile
- Path: sources/base-system/bash/tests/lastpipe3.sub
- Type: ASCII text
- Size: 166 bytes
- Line count: 11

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
    # problem in bash-5.1 running lastpipe in subshell if fd 0 is closed
    
    shopt -s lastpipe
    exec 0<&-
```
- Suggested follow-up: run the owning tests with its paired right file to verify ordering-sensitive diagnostics and option side effects.
