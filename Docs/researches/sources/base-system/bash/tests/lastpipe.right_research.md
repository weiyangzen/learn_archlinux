# Research: sources/base-system/bash/tests/lastpipe.right

## Purpose
Expected-output golden file used to compare runtime behavior of the matching test driver/subtests.

## File Profile
- Path: sources/base-system/bash/tests/lastpipe.right
- Type: ASCII text
- Size: 193 bytes
- Line count: 23

## Important Symbols / Configuration
- Declared functions: (none declared)
- Notable assignments / env toggles:
  - 22:x=x
  - 23:x=x

## Dependencies & Calls
  - No high-signal invocation lines matched; file is mostly data or expected output.

## Integration Role
Serves as approval baseline for regression detection when running the matching tests entrypoint.

## Risks
- Snapshot output is sensitive to locale, terminal quoting, and exact Bash diagnostics; drift may be expected across platforms.

## Study Notes
- Opening context (first lines):
```text
    after 1: foo = a b c
    after 2: tot = 6
    after: 7
    last = c
```
- Suggested follow-up: run the owning tests with its paired right file to verify ordering-sensitive diagnostics and option side effects.
