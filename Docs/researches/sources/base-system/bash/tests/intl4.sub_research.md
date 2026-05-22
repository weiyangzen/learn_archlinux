# Research: sources/base-system/bash/tests/intl4.sub

## Purpose
Focused subtest script used by its companion tests file to isolate a specific parser/expansion/runtime edge case.

## File Profile
- Path: sources/base-system/bash/tests/intl4.sub
- Type: Unicode text, UTF-8 text
- Size: 1091 bytes
- Line count: 35

## Important Symbols / Configuration
- Declared functions: (none declared)
- Notable assignments / env toggles:
  - 17:LC_ALL=en_US.UTF-8
  - 19:V=ಇಳಿಕೆಗಳು
  - 20:V2=${V:0:2}
  - 21:V3=${V:0:1}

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
