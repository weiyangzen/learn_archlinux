# Research: sources/base-system/bash/tests/nameref.right

## Purpose
Expected-output golden file used to compare runtime behavior of the matching test driver/subtests.

## File Profile
- Path: sources/base-system/bash/tests/nameref.right
- Type: ASCII text
- Size: 17034 bytes
- Line count: 588

## Important Symbols / Configuration
- Declared functions: (none declared)
- Notable assignments / env toggles:
  - No simple top-level assignments detected in first-pass scan.

## Dependencies & Calls
  - 4:declare -n fee="flip"
  - 5:declare -n foo="bar"
  - 30:./nameref.tests: line 106: foo: readonly variable
  - 31:./nameref.tests: line 107: foo: readonly variable
  - 34:./nameref.tests: line 119: foo: readonly variable
  - 35:./nameref.tests: line 116: foo: readonly variable
  - 42:./nameref2.sub: line 5: foo: readonly variable
  - 51:./nameref3.sub: line 29: foo: invalid indirect expansion
  - 52:./nameref3.sub: line 34: unset: bar: cannot unset: readonly variable
  - 112:./nameref5.sub: line 56: unset: three: cannot unset: readonly variable
  - 117:./nameref6.sub: line 15: typeset: x: nameref variable self references not allowed
  - 118:./nameref6.sub: line 18: typeset: x[3]: reference variable cannot be an array

## Integration Role
Serves as approval baseline for regression detection when running the matching tests entrypoint.

## Risks
- Snapshot output is sensitive to locale, terminal quoting, and exact Bash diagnostics; drift may be expected across platforms.

## Study Notes
- Opening context (first lines):
```text
    one
    two
    three
    declare -n fee="flip"
```
- Suggested follow-up: run the owning tests with its paired right file to verify ordering-sensitive diagnostics and option side effects.
