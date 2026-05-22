# Research: sources/base-system/btrfs-progs/tests/cli-tests/013-subvolume-delete-by-id/test.sh

## Purpose
This CLI test validates `btrfs subvolume delete --subvolid` behavior, including input validation, error handling for nonexistent IDs, mountpoint argument constraints, and successful deletion by subvolume ID even when path-based reachability is constrained.

## Important Symbols and Config
- `source "$TEST_TOP/common"`: imports the btrfs test harness helpers and shared environment.
- `check_prereq mkfs.btrfs` / `check_prereq btrfs`: hard prereq gates before test execution.
- `setup_root_helper`, `prepare_test_dev`, `run_check_mkfs_test_dev`, `run_check_mount_test_dev`: establish disposable test filesystem and mountpoint.
- `run_check`: assertion wrapper for commands expected to succeed.
- `run_mustfail`: assertion wrapper for commands expected to fail.
- `run_mayfail_stdout`: captures output/status for conditional handling of kernel feature support.
- `SUDO_HELPER`, `TOP`, `TEST_MNT`: harness-provided runtime variables used to invoke the btrfs binary and target mountpoint.
- Hardcoded subvolume IDs tested:
  - `256` for first created subvolume delete path.
  - `258` for deletion after remounting `subvol2`.
  - `999` as a known nonexistent ID for negative test.

## Dependencies
- External binaries: `mkfs.btrfs`, `btrfs`, `grep`, shell coreutils.
- Test harness APIs from `common` (eg `_not_run`, `_fail`, mount/mkfs wrappers).
- Kernel/ioctl support for `subvolume delete --subvolid` (feature-gated in-script).

## Integration Role
- Lives in `btrfs-progs` CLI test suite as case `013` for subvolume-ID deletion semantics.
- Contributes regression coverage for:
  - parser/type validation (`--subvolid` must be integer),
  - object existence checks,
  - argument arity checking,
  - ID-based deletion independent of path visibility from current mounted subvolume.
- Uses `_not_run` when kernel returns `Inappropriate ioctl for device`, preventing false failures on unsupported environments.

## Risks and Edge Cases
- ID assumptions (`256`, `258`) depend on creation ordering in a fresh filesystem; changes in allocator behavior or test fixture setup could destabilize the case.
- The kernel-support detection relies on matching a specific error string; localization or message changes can cause misclassification.
- Coverage is focused on immediate created IDs and one remount scenario; it does not test broader ID ranges, snapshots, nested subvolumes, or concurrent operations.

## Study Notes
- Test flow:
  1. Create three subvolumes.
  2. Assert three expected failures (non-integer, missing subvolid, extra mountpoint arg).
  3. Attempt ID delete for `256`; if unsupported ioctl, mark not-run, otherwise fail hard on other errors.
  4. Remount at `subvol2` and delete `258` by ID to prove deletion works without path reachability.
  5. Unmount and exit.
- The script is a concise example of harness-level feature detection pattern: `run_mayfail_stdout` + explicit stderr/stdout inspection + `_not_run`.
