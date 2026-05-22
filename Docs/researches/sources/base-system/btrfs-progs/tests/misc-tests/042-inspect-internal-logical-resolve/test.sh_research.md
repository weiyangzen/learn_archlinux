# Research: `sources/base-system/btrfs-progs/tests/misc-tests/042-inspect-internal-logical-resolve/test.sh`

## Purpose
This test validates `btrfs inspect-internal logical-resolve` path resolution across nested subvolumes, snapshots, and bind-mount noise. It specifically targets a historical failure mode where a child subvolume was mounted while its parent path was not directly accessible.

## Important Symbols and Configuration
- `source "$TEST_TOP/common"`: imports the btrfs-progs test harness helpers/environment.
- `setup_root_helper`, `prepare_test_dev`: prepare privileged execution and disposable test block device.
- Prerequisites:
  - `check_prereq btrfs`
  - `check_prereq mkfs.btrfs`
- Local function `check_logical_offset_filename(offset)`:
  - Calls `btrfs inspect-internal logical-resolve <offset> <mountpoint>` via `run_check_stdout`.
  - For each returned line:
    - Logs `inode ...` informational lines.
    - Fails if a returned file path does not exist (`[ ! -f "$file" ]`).
- Filesystem topology built by test:
  - Top subvolume: `@`
  - Child subvolumes: `@/vol1`, `@/vol1/subvol1`
  - Snapshots: `@/snap1`, `@/vol1/snapshot1`
- IDs captured:
  - `vol1id=$(... rootid ... @/vol1)`
  - `subvol1id=$(... rootid ... @/vol1/subvol1)`
- Test data creation:
  - Two 150 MiB zero-filled files (`file1`, `file2`) to ensure multiple extent items.
- Mount scenarios:
  - Mount `subvol=/@/vol1`
  - Add bind mounts (`mnt2`, `mnt3`) intentionally to create ambiguous mount paths.
  - Mount `subvol=/@/vol1/subvol1`
- Offset extraction:
  - `btrfs inspect-internal dump-tree -t <rootid> <device> | awk '/disk byte/ { print $5 }'`

## Dependencies
- External tools/binaries:
  - `btrfs` userspace tool from this repo (`$TOP/btrfs`)
  - `mkfs.btrfs`, `mount`, `dd`, `awk`, standard shell utilities
- Test harness helpers from `common`:
  - `run_check`, `run_check_stdout`, `run_check_mkfs_test_dev`, `run_check_mount_test_dev`, `run_check_umount_test_dev`, `_log`, `_fail`
- Requires root-capable execution through `$SUDO_HELPER`.

## Integration Role
- Lives in btrfs-progs misc test suite as a regression/behavior test for logical-to-path resolution internals.
- Exercises command behavior against real on-disk metadata instead of mocked inputs.
- Confirms resolver behavior remains stable even when multiple mount aliases (bind mounts) exist.

## Risks and Edge Cases
- Output parsing fragility:
  - `awk '/disk byte/ { print $5 }'` depends on stable `dump-tree` output format.
- Performance/runtime:
  - Writing two 150 MiB files can be non-trivial in constrained CI.
- Environment assumptions:
  - Requires mount permissions, loop/test device setup, and compatible kernel btrfs features.
- Path validation strictness:
  - Treats non-`inode` output lines as paths; unexpected output format could cause false failures.
- Non-deterministic valid path choice:
  - Comment notes resolver may return original mount path or `mnt3`; test accepts either implicitly by checking existence.

## Study Notes
- This is effectively a mount namespace/path canonicalization regression test centered on `logical-resolve`.
- The test focuses on correctness of returned path accessibility, not exact string equality of path outputs.
- Snapshot creation is used to increase reference complexity (shared extents across trees), improving coverage of resolver traversal logic.
