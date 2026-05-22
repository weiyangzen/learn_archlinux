# Research: sources/base-system/btrfs-progs/tests/mkfs-tests.sh

## Purpose
Runner for mkfs-focused test cases under `mkfs-tests/*`.

## Important symbols/config
- Preconditions: `mkfs.btrfs`, `btrfs`, kernel btrfs support.
- Per-case execution of `test.sh` with optional `TEST`/`TEST_FROM` selection.
- Invokes `check_test_results` after successful case execution.

## Dependencies
- `common` framework and functional mkfs/check binaries.

## Integration role
Category-level orchestrator for filesystem creation option/behavior regressions.

## Risks
- Missing/non-executable `test.sh` is fatal.
- mkfs operations can require careful cleanup if interrupted.

## Study notes
- Pattern is nearly identical to `misc-tests.sh` and `cli-tests.sh`, differing mostly in prerequisites and labels.
