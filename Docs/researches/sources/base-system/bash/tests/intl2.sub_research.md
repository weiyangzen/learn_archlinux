# Research: sources/base-system/bash/tests/intl2.sub

## Purpose
Focused subtest script used by its companion tests file to isolate a specific parser/expansion/runtime edge case.

## File Profile
- Path: sources/base-system/bash/tests/intl2.sub
- Type: ASCII text
- Size: 1126 bytes
- Line count: 31

## Important Symbols / Configuration
- Declared functions: (none declared)
- Notable assignments / env toggles:
  - 25:LANG=C printf '%.4f\n' 1
  - 26:LANG=C /usr/bin/printf '%.4f\n' 1

## Dependencies & Calls
  - No high-signal invocation lines matched; file is mostly data or expected output.

## Integration Role
Provides scenario-level coverage called from a parent tests file; often used for historical bug reproductions and parser corner cases.

## Risks
- Locale-dependent logic (collation/UTF-8/class matching/number formatting) can fail when required locales are missing.

## Study Notes
- Opening context (first lines):
```text
    #   This program is free software: you can redistribute it and/or modify
    #   it under the terms of the GNU General Public License as published by
    #   the Free Software Foundation, either version 3 of the License, or
    #   (at your option) any later version.
```
- Suggested follow-up: run the owning tests with its paired right file to verify ordering-sensitive diagnostics and option side effects.
