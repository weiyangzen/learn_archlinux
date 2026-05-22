# Research: sources/base-system/bash/tests/glob6.sub

## Purpose
Focused subtest script used by its companion tests file to isolate a specific parser/expansion/runtime edge case.

## File Profile
- Path: sources/base-system/bash/tests/glob6.sub
- Type: ASCII text
- Size: 1794 bytes
- Line count: 69

## Important Symbols / Configuration
- Declared functions: (none declared)
- Notable assignments / env toggles:
  - 19:ORIG=$PWD
  - 20:GLOBDIR=$TMPDIR/bash-glob-$$
  - 27:pat='ab\cd*'
  - 29:pat='\.'
  - 35:a='\**.c'
  - 44:p='searchable/\.'
  - 47:p='searchable/\./.'
  - 50:p='readable/\.'

## Dependencies & Calls
  - No high-signal invocation lines matched; file is mostly data or expected output.

## Integration Role
Provides scenario-level coverage called from a parent tests file; often used for historical bug reproductions and parser corner cases.

## Risks
- Uses temp directories/files; stale artifacts or permissions can produce non-deterministic failures.
- Job-control tests are timing and TTY sensitive; failures may be environmental rather than parser regressions.

## Study Notes
- Opening context (first lines):
```text
    #   This program is free software: you can redistribute it and/or modify
    #   it under the terms of the GNU General Public License as published by
    #   the Free Software Foundation, either version 3 of the License, or
    #   (at your option) any later version.
```
- Suggested follow-up: run the owning tests with its paired right file to verify ordering-sensitive diagnostics and option side effects.
