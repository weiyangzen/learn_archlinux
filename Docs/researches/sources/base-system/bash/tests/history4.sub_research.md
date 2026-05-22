# Research: sources/base-system/bash/tests/history4.sub

## Purpose
Focused subtest script used by its companion tests file to isolate a specific parser/expansion/runtime edge case.

## File Profile
- Path: sources/base-system/bash/tests/history4.sub
- Type: ASCII text
- Size: 1265 bytes
- Line count: 47

## Important Symbols / Configuration
- Declared functions: (none declared)
- Notable assignments / env toggles:
  - 14:HISTFILE=$TMPDIR/newhistory-$$
  - 19:HISTSIZE=32
  - 20:HISTFILESIZE=32
  - 40:input="$(cat $HISTFILE)

## Dependencies & Calls
  - 14:HISTFILE=$TMPDIR/newhistory-$$
  - 22:set -o history
  - 23:history -c
  - 32:history -w
  - 33:set +o history
  - 36:printf $'HISTFILE=\n\cRleft\cO\cO\cO\cO\n' | HISTSIZE= ${THIS_SH} --norc -i 2>/dev/null
  - 38:printf $'HISTFILE=\n\cRleft\cO\cO\cO\cO\n' | HISTSIZE=8 ${THIS_SH} --norc -i 2>/dev/null
  - 45:printf "$input" | HISTSIZE= HISTFILE= ${THIS_SH} --norc -i 2>/dev/null
  - 47:printf "$input" | HISTSIZE=6 HISTFILE= ${THIS_SH} --norc -i 2>/dev/null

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
