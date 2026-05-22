# Research: sources/base-system/bash/tests/intl.right

## Purpose
Expected-output golden file used to compare runtime behavior of the matching test driver/subtests.

## File Profile
- Path: sources/base-system/bash/tests/intl.right
- Type: Unicode text, UTF-8 text
- Size: 997 bytes
- Line count: 67

## Important Symbols / Configuration
- Declared functions: (none declared)
- Notable assignments / env toggles:
  - No simple top-level assignments detected in first-pass scan.

## Dependencies & Calls
  - 53:./unicode3.sub: line 5: $'5\247@3\231+\306S8\237\242\352\263': command not found
  - 54:./unicode3.sub: line 7: cd: $'5\247@3\231+\306S8\237\242\352\263': No such file or directory

## Integration Role
Serves as approval baseline for regression detection when running the matching tests entrypoint.

## Risks
- Snapshot output is sensitive to locale, terminal quoting, and exact Bash diagnostics; drift may be expected across platforms.

## Study Notes
- Opening context (first lines):
```text
    é
    1
    AéB
    B
```
- Suggested follow-up: run the owning tests with its paired right file to verify ordering-sensitive diagnostics and option side effects.
