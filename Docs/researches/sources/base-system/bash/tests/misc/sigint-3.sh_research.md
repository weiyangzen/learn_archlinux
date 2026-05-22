# Research: sources/base-system/bash/tests/misc/sigint-3.sh

## Purpose
Tests `wait` behavior with multiple background jobs and repeated `wait` invocations.

## Important symbols and config
- Launches three `sleep 5 &` jobs.
- Executes `wait`, prints marker, then executes a second `wait`.
- Ends with explicit `exit`.

## Dependencies
- Job control/process management in Bash.

## Integration role
Validates semantics of waiting for all children, then calling `wait` again after children are reaped.

## Risks
- Exit statuses and second-`wait` behavior may differ with shell options/platform nuances.
- Timing assumptions may be fragile under heavy system load.

## Study notes
Companion to `sigint-4.sh`, which adds trap handling to the same structural scenario.
