# Research: sources/base-system/bash/tests/history3.sub

## Purpose
Focused subtest script used by its companion tests file to isolate a specific parser/expansion/runtime edge case.

## File Profile
- Path: sources/base-system/bash/tests/history3.sub
- Type: ASCII text
- Size: 1023 bytes
- Line count: 52

## Important Symbols / Configuration
- Declared functions: (none declared)
- Notable assignments / env toggles:
  - 17:HISTFILE=$TMPDIR/history-$$

## Dependencies & Calls
  - 16:set -o history
  - 17:HISTFILE=$TMPDIR/history-$$
  - 19:history -c
  - 27:history ; echo 
  - 29:history -d 2-4
  - 31:history
  - 37:history -d 6--1
  - 38:history ; echo
  - 40:history -d 16-40
  - 41:history -d 1-200
  - 42:history -d -20-50
  - 43:history -d 1--50

## Integration Role
Provides scenario-level coverage called from a parent tests file; often used for historical bug reproductions and parser corner cases.

## Risks
- Uses temp directories/files; stale artifacts or permissions can produce non-deterministic failures.
- History/histexp behavior depends on interactive semantics and shell options; CI invocation mode can alter results.

## Study Notes
- Opening context (first lines):
```text
    #   This program is free software: you can redistribute it and/or modify
    #   it under the terms of the GNU General Public License as published by
    #   the Free Software Foundation, either version 3 of the License, or
    #   (at your option) any later version.
```
- Suggested follow-up: run the owning tests with its paired right file to verify ordering-sensitive diagnostics and option side effects.
