# Research: sources/base-system/bash/tests/glob2.sub

## Purpose
Focused subtest script used by its companion tests file to isolate a specific parser/expansion/runtime edge case.

## File Profile
- Path: sources/base-system/bash/tests/glob2.sub
- Type: ASCII text
- Size: 1607 bytes
- Line count: 65

## Important Symbols / Configuration
- Declared functions: (none declared)
- Notable assignments / env toggles:
  - 24:var='ab\'
  - 44:LC_ALL=zh_TW.big5
  - 54:IFS=$alpha read a b c <<<"$v"
  - 62:a=$'\u3b1'
  - 65:LC_ALL=zh_TW.big5 ${THIS_SH} -c $'[[ \u3b1 = \u3b1 ]]' && echo ok 7

## Dependencies & Calls
  - 14:. ./test-glue-functions
  - 46:read a b c <<< $'\u3b1 b c\n'
  - 54:IFS=$alpha read a b c <<<"$v"
  - 65:LC_ALL=zh_TW.big5 ${THIS_SH} -c $'[[ \u3b1 = \u3b1 ]]' && echo ok 7

## Integration Role
Provides scenario-level coverage called from a parent tests file; often used for historical bug reproductions and parser corner cases.

## Risks
- Locale-dependent logic (collation/UTF-8/class matching/number formatting) can fail when required locales are missing.
- Here-doc/here-string parsing cases are brittle; small parser changes may alter warnings and syntax-error boundaries.

## Study Notes
- Opening context (first lines):
```text
    #   This program is free software: you can redistribute it and/or modify
    #   it under the terms of the GNU General Public License as published by
    #   the Free Software Foundation, either version 3 of the License, or
    #   (at your option) any later version.
```
- Suggested follow-up: run the owning tests with its paired right file to verify ordering-sensitive diagnostics and option side effects.
