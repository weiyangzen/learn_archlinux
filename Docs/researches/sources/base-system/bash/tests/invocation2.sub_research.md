# Research: sources/base-system/bash/tests/invocation2.sub

## Purpose
Focused subtest script used by its companion tests file to isolate a specific parser/expansion/runtime edge case.

## File Profile
- Path: sources/base-system/bash/tests/invocation2.sub
- Type: ASCII text
- Size: 1482 bytes
- Line count: 50

## Important Symbols / Configuration
- Declared functions: (none declared)
- Notable assignments / env toggles:
  - 50:SHELLOPTS=$SHELLOPTS

## Dependencies & Calls
  - 24:${THIS_SH} -c 'echo $SHELLOPTS'
  - 27:${THIS_SH} +B -c 'echo $SHELLOPTS'
  - 28:${THIS_SH} +o braceexpand -c 'echo $SHELLOPTS'
  - 31:if ${THIS_SH} -f -c 'echo $SHELLOPTS' | grep noglob 2>&1; then
  - 38:set -o noglob
  - 39:if ${THIS_SH} -c 'echo $SHELLOPTS' | grep noglob 2>&1; then
  - 46:set -o braceexpand
  - 49:# but assigning to SHELLOPTS is an error; have to use set -o/+o

## Integration Role
Provides scenario-level coverage called from a parent tests file; often used for historical bug reproductions and parser corner cases.

## Risks
- Primary risk is regression-obscuring coupling: this artifact is consumed by a harness and depends on stable ordering/formatting.

## Study Notes
- Opening context (first lines):
```text
    #   This program is free software: you can redistribute it and/or modify
    #   it under the terms of the GNU General Public License as published by
    #   the Free Software Foundation, either version 3 of the License, or
    #   (at your option) any later version.
```
- Suggested follow-up: run the owning tests with its paired right file to verify ordering-sensitive diagnostics and option side effects.
