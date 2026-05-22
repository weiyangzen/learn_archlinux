# Research: `sources/base-system/btrfs-progs/tests/misc-tests/024-inspect-internal-rootid/test.sh`

## Purpose
This shell test validates `btrfs inspect-internal rootid` behavior on a prepared Btrfs test filesystem. It checks that:
- Different subvolumes have distinct root IDs.
- Regular files/directories inherit the root ID of their containing subvolume.
- Error handling works for a missing path and for a non-Btrfs path.

## Important Symbols and Config
- `source "$TEST_TOP/common"`: imports the btrfs-progs test harness helpers and shared environment.
- `check_prereq mkfs.btrfs` and `check_prereq btrfs`: hard prerequisites for formatting and command testing.
- `prepare_test_dev`, `run_check_mkfs_test_dev`, `run_check_mount_test_dev`, `run_check_umount_test_dev`: lifecycle helpers for ephemeral test block device setup/teardown.
- `run_check`, `run_mustfail`, `_fail`: assertion/command wrappers from the harness.
- `$TOP/btrfs`: path to the btrfs binary under test (not necessarily system-installed binary).
- `_get_subvolid <path>`: helper call used to fetch root/subvolume ID for each target path.

## Dependencies
- Bash runtime (`#!/bin/bash`).
- btrfs-progs test framework (`$TEST_TOP/common` and all imported helper functions).
- Privilege mediation through `$SUDO_HELPER` for write access on mountpoint.
- Btrfs-capable test environment where mkfs, mount, subvolume operations are available.

## Integration Role
- Lives in `tests/misc-tests`, acting as a regression/invariant test for `inspect-internal rootid` semantics.
- Exercises both positive and negative command paths.
- Helps gate behavior consistency when changing inspect-internal code paths, path resolution, or rootid lookup logic.

## Risks and Edge Cases
- Relies on helper `_get_subvolid`; if helper behavior changes, assertions may pass/fail for harness reasons rather than CLI semantics.
- Assumes stable numeric comparison output from `_get_subvolid`; unexpected stderr/stdout formatting could break checks.
- Uses `/dev/null` as canonical non-Btrfs failure target; if command validation logic changes ordering, failure reason may differ while still failing correctly.
- No explicit cleanup trap inside this file; teardown depends on normal control flow and shared harness behavior.

## Study Notes
- Test structure is straightforward: setup -> create subvolumes/files -> capture IDs -> assert relationships -> assert expected failures -> unmount.
- Key invariants encoded:
  - `.` rootid differs from `sub` and `sub/subsub`.
  - `dir`, `file1`, and `dir/file2` match root `.`.
  - `sub/file3` matches subvolume `sub`.
- Useful as a reference when diagnosing rootid mismatches between nested subvolumes and ordinary inode paths.
