# Research: sources/base-system/bash/tests/glob.right

## Purpose
Expected-output golden file used to compare runtime behavior of the matching test driver/subtests.

## File Profile
- Path: sources/base-system/bash/tests/glob.right
- Type: data
- Size: 4170 bytes
- Line count: 279

## Important Symbols / Configuration
- Declared functions: (none declared)
- Notable assignments / env toggles:
  - No simple top-level assignments detected in first-pass scan.

## Dependencies & Calls
  - 160:./glob.tests: line 67: no match: tmp/*4

## Integration Role
Serves as approval baseline for regression detection when running the matching tests entrypoint.

## Risks
- Snapshot output is sensitive to locale, terminal quoting, and exact Bash diagnostics; drift may be expected across platforms.

## Study Notes
- Opening context (first lines):
```text
    foo/bar foobar/bar
    ok 1
    ok 2
    ok 3
```
- Suggested follow-up: run the owning tests with its paired right file to verify ordering-sensitive diagnostics and option side effects.
