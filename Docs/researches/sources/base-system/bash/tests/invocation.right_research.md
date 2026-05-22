# Research: sources/base-system/bash/tests/invocation.right

## Purpose
Expected-output golden file used to compare runtime behavior of the matching test driver/subtests.

## File Profile
- Path: sources/base-system/bash/tests/invocation.right
- Type: ASCII text
- Size: 2640 bytes
- Line count: 104

## Important Symbols / Configuration
- Declared functions: (none declared)
- Notable assignments / env toggles:
  - No simple top-level assignments detected in first-pass scan.

## Dependencies & Calls
  - 78:./invocation1.sub: line 40: BASHOPTS: readonly variable
  - 85:./invocation2.sub: line 50: SHELLOPTS: readonly variable
  - 91:    done <<< a; echo answer was $REPLY;
  - 103:./invocation.tests: ./x23: nosuchfile: bad interpreter: No such file or directory

## Integration Role
Serves as approval baseline for regression detection when running the matching tests entrypoint.

## Risks
- Snapshot output is sensitive to locale, terminal quoting, and exact Bash diagnostics; drift may be expected across platforms.

## Study Notes
- Opening context (first lines):
```text
    .: .: Is a directory
    bash: -c: option requires an argument
    bash: --badopt: invalid option
    bash [GNU long option] [option] ...
```
- Suggested follow-up: run the owning tests with its paired right file to verify ordering-sensitive diagnostics and option side effects.
