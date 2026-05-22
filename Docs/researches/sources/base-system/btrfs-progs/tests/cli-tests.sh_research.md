# Research: sources/base-system/btrfs-progs/tests/cli-tests.sh

## Purpose
Driver for CLI coverage tests under `tests/cli-tests/*`, executing each case's `test.sh`.

## Important symbols/config
- Environment bootstrap: computes `TOP`, `TEST_TOP`, `RESULTS`, exports context vars.
- Preconditions: `check_prereq btrfs`, `check_kernel_support`.
- Supports selective execution via `TEST` and `TEST_FROM`.
- On failure optionally dumps logs when `TEST_LOG` contains `dump`.

## Dependencies
- Shared framework script `common`.
- Executable `btrfs` binary at `$TOP`.

## Integration role
Category-specific runner for command-line interface behavior and option validation tests.

## Risks
- Hard-fails if any test dir lacks executable `test.sh`.
- Direct `cd` sequencing assumes no unexpected directory deletion during tests.

## Study notes
- Similar control flow is reused across `misc-tests.sh`, `mkfs-tests.sh`, and `fuzz-tests.sh`.
