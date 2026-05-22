# Research: sources/base-system/btrfs-progs/tests/cli-tests/020-dry-run/test.sh

## Purpose
This shell test validates `btrfs` global `--dry-run` behavior for `subvolume delete`, ensuring dry-run executions do not remove subvolumes while a real delete does.

## Important Symbols / Config
- `source "$TEST_TOP/common"`: imports shared test harness helpers and environment.
- `setup_root_helper`: configures privileged command execution (`$SUDO_HELPER`).
- `setup_loopdevs 4`, `prepare_loopdevs`: provisions 4 loop devices for isolated filesystem testing.
- `loopdevs[]`: array of block devices used to create a RAID1 Btrfs filesystem.
- `TEST_DEV=${loopdevs[1]}`: selects a device reference for mount helper routines.
- `run_check`: wrapper asserting command success.
- `run_mustfail "subv2 should not exist" ...`: asserts expected failure condition.
- `$TOP/mkfs.btrfs`, `$TOP/btrfs`: test-built binaries under harness control.
- `$TEST_MNT`: mountpoint used for subvolume operations.

## Behavior Summary
1. Creates a RAID1 Btrfs filesystem on 4 loop devices and mounts it.
2. Creates subvolumes `subv1` through `subv4`.
3. Performs one real delete on `subv2`.
4. Executes three dry-run delete variants over `subv*`:
- plain `--dry-run subvolume delete`
- `--dry-run ... --commit-after`
- `--dry-run ... --commit-each`
5. Verifies state:
- `subv2` is absent (real delete worked).
- `subv1`, `subv3`, `subv4` still exist (dry-run caused no deletion).
6. Unmounts and cleans loop devices.

## Dependencies
- Bash runtime.
- Btrfs test harness (`$TEST_TOP/common`) and its helper functions.
- Privilege escalation path via `$SUDO_HELPER`.
- Loop device support and mount capability in test environment.
- Built artifacts: `mkfs.btrfs` and `btrfs` at `$TOP`.

## Integration Role
- Located in CLI tests suite (`tests/cli-tests/020-dry-run`), this acts as a regression/integration test for command-line semantic guarantees of `--dry-run`.
- It specifically guards interactions between dry-run mode and subvolume delete commit flags.

## Risks / Fragility
- Uses shell glob `"$TEST_MNT/subv"*`; if unrelated matching entries appear in mountpoint, test intent could be polluted.
- Relies on timing/environment stability (`sleep 1`), which may indicate race-avoidance heuristics.
- Requires root-like operations (loop setup, mkfs, mount), so CI/container constraints can cause non-functional failures.
- Only checks existence outcomes; does not verify dry-run output text or transaction internals.

## Study Notes
- This test is narrowly scoped to `subvolume delete`; other commands with `--dry-run` are not covered here.
- Combining `--dry-run` with `--commit-after` and `--commit-each` is explicitly tested to ensure commit flags do not override dry-run semantics.
- Good reference when auditing behavior changes in CLI option parsing or subvolume delete execution paths.
