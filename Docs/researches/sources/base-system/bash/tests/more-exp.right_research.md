# Research: sources/base-system/bash/tests/more-exp.right

## Purpose
Expected-output golden file used to compare runtime behavior of the matching test driver/subtests.

## File Profile
- Path: sources/base-system/bash/tests/more-exp.right
- Type: ASCII text
- Size: 3651 bytes
- Line count: 214

## Important Symbols / Configuration
- Declared functions: (none declared)
- Notable assignments / env toggles:
  - No simple top-level assignments detected in first-pass scan.

## Dependencies & Calls
  - 111:./more-exp.tests: line 285: abc=def: command not found
  - 187:./more-exp.tests: line 436: ${#:}: bad substitution
  - 188:./more-exp.tests: line 438: ${#/}: bad substitution
  - 189:./more-exp.tests: line 440: ${#%}: bad substitution
  - 190:./more-exp.tests: line 442: ${#=}: bad substitution
  - 191:./more-exp.tests: line 444: ${#+}: bad substitution
  - 192:./more-exp.tests: line 446: ${#1xyz}: bad substitution
  - 193:./more-exp.tests: line 449: #: %: arithmetic syntax error: operand expected (error token is "%")

## Integration Role
Serves as approval baseline for regression detection when running the matching tests entrypoint.

## Risks
- Snapshot output is sensitive to locale, terminal quoting, and exact Bash diagnostics; drift may be expected across platforms.

## Study Notes
- Opening context (first lines):
```text
    argv[1] = <aaa bbb ccc>
    argv[1] = <aaa bbb ccc>
    argv[1] = <baz:bar>
    argv[1] = <baz:bar>
```
- Suggested follow-up: run the owning tests with its paired right file to verify ordering-sensitive diagnostics and option side effects.
