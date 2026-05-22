# Research: sources/base-system/btrfs-progs/tests/fsck-tests/052-init-csum-tree/test.sh

## Purpose
This test validates that `btrfs check --init-csum-tree` can rebuild/initialize checksum tree metadata without failing across mixed extent states and mount option histories (notably `nodatasum` -> `datasum`), then confirms a follow-up normal `btrfs check` is clean.

## Important Symbols and Config
- `source "$TEST_TOP/common"`: pulls in shared test harness helpers and environment.
- Prereqs:
  - `check_prereq btrfs`
  - `check_global_prereq fallocate`
  - `check_global_prereq dd`
- Device lifecycle helpers:
  - `setup_root_helper`, `prepare_test_dev`, `run_check_mkfs_test_dev`
  - `run_check_mount_test_dev`, `run_check_umount_test_dev`
- Mount-option transitions:
  - Initial mount with `-o nodatasum`
  - Remount with `-o remount,datasum`
  - Later remount with `-o remount,compress`
- Workload shape created on test FS:
  - `nodatasum_file` written under `nodatasum`
  - `prealloc1` full preallocation only
  - `prealloc2` preallocated then partially written
  - `regular` normal random data
  - `regular_with_holes` plus punched hole (`fallocate -p`)
  - `complex` preallocated then partially written
  - `compressed` written under compression mount
  - Snapshot of root subvolume (`subvolume snapshot`) to enforce shared extents
- Validation commands:
  - `btrfs check --force --init-csum-tree "$TEST_DEV"`
  - `btrfs check "$TEST_DEV"`

## Dependencies
- External tools: `btrfs` userspace tool, `dd`, `fallocate`, `mount`, `sync`.
- Test framework contract from `common`:
  - `run_check` for command wrapping/assertion
  - Environment vars like `TEST_MNT`, `TEST_DEV`, `TOP`, `SUDO_HELPER`, `TEST_TOP`.
- Requires privileged operations (mount/remount/check against block device).

## Integration Role
- Located in `fsck-tests`, this script is a focused regression/coverage test for fsck behavior during checksum tree init.
- It complements other fsck tests by targeting mixed file extent patterns and cross-feature interactions (nodatasum, holes, prealloc, compression, snapshots/shared extents).
- It acts as a guard against `--init-csum-tree` regressions where data extents have heterogeneous checksum expectations.

## Risks and Edge Cases
- Likely intent mismatch in the “complex” sequence:
  - Comment says “preallocated, written, then hole”.
  - Hole punching line targets `regular_with_holes` again, not `complex`.
  - This may reduce intended coverage for the `complex` file path.
- Heavy reliance on remount semantics and loop device readiness (`cond_wait_for_loopdevs`) can be environment-sensitive.
- Random-data writes (`/dev/urandom`) are fine for correctness but can hide reproducibility details when debugging rare failures.

## Study Notes
- Key scenario is checksum-policy transition at inode creation time: files created under `nodatasum` should coexist with later datasum/compressed/shared extents when csum tree is initialized.
- Snapshot creation is strategically important; it ensures extent sharing and exercises dedup-like/shared reference paths in fsck traversal.
- This test checks both operation success and post-condition consistency (`check` after `--init-csum-tree`), making it a two-phase integrity assertion.
