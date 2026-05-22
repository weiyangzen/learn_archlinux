# Research: sources/base-system/bash/tests/jobs.right

## Purpose
Expected-output golden file used to compare runtime behavior of the matching test driver/subtests.

## File Profile
- Path: sources/base-system/bash/tests/jobs.right
- Type: ASCII text
- Size: 3797 bytes
- Line count: 131

## Important Symbols / Configuration
- Declared functions: (none declared)
- Notable assignments / env toggles:
  - No simple top-level assignments detected in first-pass scan.

## Dependencies & Calls
  - 1:./jobs2.sub: line 9: fg: job 1 started without job control
  - 31:./jobs5.sub: line 40: wait: %8: no such job
  - 35:./jobs5.sub: line 71: declare: wpid: not found
  - 36:./jobs5.sub: line 74: wait: `invalid-varname': not a valid identifier
  - 37:./jobs5.sub: line 76: wait: WV: cannot unset: readonly variable
  - 40:./jobs7.sub: line 5: fg: no current jobs
  - 44:./jobs.tests: line 45: wait: %1: no such job
  - 45:./jobs.tests: line 50: fg: no job control
  - 48:./jobs.tests: line 70: wait: `1-1': not a pid or valid job spec
  - 49:./jobs.tests: line 71: wait: `-4': not a pid or valid job spec
  - 58:./jobs.tests: line 96: wait: %2: no such job
  - 71:./jobs.tests: line 123: fg: %2: no such job

## Integration Role
Serves as approval baseline for regression detection when running the matching tests entrypoint.

## Risks
- Snapshot output is sensitive to locale, terminal quoting, and exact Bash diagnostics; drift may be expected across platforms.

## Study Notes
- Opening context (first lines):
```text
    ./jobs2.sub: line 9: fg: job 1 started without job control
    fg: 1
    Waiting for job 0
    job 0 returns 0
```
- Suggested follow-up: run the owning tests with its paired right file to verify ordering-sensitive diagnostics and option side effects.
