# Research: sources/base-system/bash/tests/globstar3.sub

## Purpose
Focused subtest script used by its companion tests file to isolate a specific parser/expansion/runtime edge case.

## File Profile
- Path: sources/base-system/bash/tests/globstar3.sub
- Type: ASCII text
- Size: 907 bytes
- Line count: 37

## Important Symbols / Configuration
- Declared functions: (none declared)
- Notable assignments / env toggles:
  - 14:olddir=$PWD
  - 17:SCRATCH=${TMPDIR}/scratch-$$

## Dependencies & Calls
  - 29:shopt -s globstar

## Integration Role
Provides scenario-level coverage called from a parent tests file; often used for historical bug reproductions and parser corner cases.

## Risks
- Uses temp directories/files; stale artifacts or permissions can produce non-deterministic failures.
- Globbing option state is global; missing reset can cascade side effects into later test sections.

## Study Notes
- Opening context (first lines):
```text
    #   This program is free software: you can redistribute it and/or modify
    #   it under the terms of the GNU General Public License as published by
    #   the Free Software Foundation, either version 3 of the License, or
    #   (at your option) any later version.
```
- Suggested follow-up: run the owning tests with its paired right file to verify ordering-sensitive diagnostics and option side effects.
