# Research: sources/base-system/btrfs-progs/tests/fsck-tests/059-shrunk-device/test.sh

## Purpose
This shell test validates that `btrfs check` detects a loop-backed block device whose backing file has been shrunk below filesystem `total_bytes` recorded in on-disk device metadata.

## Important symbols and configuration
- `source "$TEST_TOP/common"`: imports shared test harness helpers and environment.
- `setup_root_helper`: prepares privileged execution wrapper (`$SUDO_HELPER`) for loop/mkfs/check operations.
- `file="img"`: local test backing file name.
- `_mktemp_local "$file" 1g`: creates a local sparse/temp file initially sized to 1 GiB.
- `dev=$(run_check_stdout $SUDO_HELPER losetup --find --show "$file")`: allocates a loop device and captures its path.
- `run_check $SUDO_HELPER "$TOP/mkfs.btrfs" -f "$dev"`: creates a fresh Btrfs filesystem.
- `truncate -s 996m "$file"`: shrinks backing file after detaching loop mapping.
- `run_mustfail ... "$TOP/btrfs" check "$dev"`: assertion: `btrfs check` must fail after shrink.

## Dependencies
- Bash runtime.
- Test harness variables/functions from `tests/common` (or equivalent resolved by `$TEST_TOP/common`): `run_check`, `run_check_stdout`, `run_mustfail`, `_mktemp_local`, `setup_root_helper`.
- External tools: `losetup`, `truncate`, `rm`.
- Built artifacts/tools: `$TOP/mkfs.btrfs`, `$TOP/btrfs`.
- Privilege escalation path through `$SUDO_HELPER`.

## Integration role in repository
This test is part of `btrfs-progs` fsck test coverage (`tests/fsck-tests`). It specifically guards checker behavior around device-size inconsistencies, complementing general corruption/repair tests by targeting an operational edge case (backing device shrink) that can happen in loop or virtualized workflows.

## Risks and edge cases
- Size assumptions in comments mention “original device size ... 2G” while script creates `1g`; this mismatch may reflect harness behavior or stale commentary and can confuse maintenance.
- Requires loop device support and sufficient permissions; failures may be environmental, not functional.
- If harness cleanup is interrupted, loop device leakage is possible despite explicit detach calls.
- `996m` threshold assumes empty filesystem metadata fits; future mkfs layout changes could alter the exact safe-shrink boundary.

## Study notes
- Core validation pattern: create FS -> detach loop -> shrink backing file -> reattach loop -> expect `btrfs check` failure.
- The test checks negative-path correctness (`run_mustfail`) rather than output text, making it resilient to minor message changes.
- Useful reference for writing additional tests around online/offline device-size drift and metadata sanity checks.
