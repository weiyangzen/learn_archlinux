# Research: sources/base-system/bash/tests/history2.sub

## Purpose
Focused subtest script used by its companion tests file to isolate a specific parser/expansion/runtime edge case.

## File Profile
- Path: sources/base-system/bash/tests/history2.sub
- Type: ASCII text
- Size: 164 bytes
- Line count: 10

## Important Symbols / Configuration
- Declared functions: (none declared)
- Notable assignments / env toggles:
  - 2:HISTSIZE=256
  - 3:HISTFILE=/dev/null

## Dependencies & Calls
  - 1:set -o history
  - 7:echo $(fc -nl -1)
  - 10:fc -nl -1

## Integration Role
Provides scenario-level coverage called from a parent tests file; often used for historical bug reproductions and parser corner cases.

## Risks
- History/histexp behavior depends on interactive semantics and shell options; CI invocation mode can alter results.

## Study Notes
- Opening context (first lines):
```text
    set -o history
    HISTSIZE=256
    HISTFILE=/dev/null
    
```
- Suggested follow-up: run the owning tests with its paired right file to verify ordering-sensitive diagnostics and option side effects.
