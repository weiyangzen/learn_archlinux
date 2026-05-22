# Research: sources/base-system/btrfs-progs/tests/convert-tests/017-fs-near-full/test.sh

## Purpose
This shell test validates that `btrfs-convert` does not generate Btrfs extents beyond the block-device boundary when converting a nearly full ext4 filesystem. The scenario intentionally places allocations near the filesystem tail to stress extent mapping logic.

## Important Symbols and Config
- `source "$TEST_TOP/common"` and `source "$TEST_TOP/common.convert"`: imports shared harness utilities and convert-test helpers.
- `check_prereq btrfs-convert`: requires convert tool support in test environment.
- `check_global_prereq mke2fs` and `check_global_prereq fallocate`: enforces external tools needed to construct the repro layout.
- `setup_root_helper`: configures privileged command wrapper (`$SUDO_HELPER`).
- `prepare_test_dev 1G`: provisions a 1 GiB scratch test device.
- `convert_test_prep_fs ext4 mke2fs -t ext4 -b 4096`: creates/mounts ext4 with explicit 4 KiB block size.
- `run_check $SUDO_HELPER fallocate -l 200M "$TEST_MNT/file$i"` in loop (1..4): consumes ~800 MiB.
- `run_check $SUDO_HELPER fallocate -l 205M "$TEST_MNT/file$i"` in loop (1..4): extends each file by 5 MiB, pushing late allocations toward filesystem end.
- `run_check_umount_test_dev`: clean unmount before conversion.
- `convert_test_do_convert`: executes conversion and post-check path (comment indicates `btrfs check` is invoked).

## Dependencies
- Internal test framework files:
  - `common`
  - `common.convert`
- External binaries:
  - `btrfs-convert`
  - `mke2fs`
  - `fallocate`
  - sudo/root helper plumbing via framework.

## Integration Role
- Lives under Btrfs convert regression tests (`tests/convert-tests`).
- Acts as a targeted reproducer for near-capacity allocation edge cases that may create invalid inline/device extents during ext4->Btrfs conversion.
- Relies on shared convert harness to standardize setup, command execution checks, cleanup, and filesystem verification.

## Risks and Failure Modes
- Environment sensitivity: relies on allocator behavior placing final extents near filesystem end; different kernel/filesystem behavior could reduce determinism.
- Privilege/device constraints: requires root-like operations and disposable block device setup.
- Toolchain assumptions: missing or incompatible `mke2fs`/`fallocate`/`btrfs-convert` versions can cause prereq failures unrelated to regression.
- Capacity math is tight by design; if filesystem overhead differs significantly, allocation pattern may shift and weaken test intent.

## Study Notes
- Core test idea: create high occupancy first, then small incremental growth to scatter/relocate extents into tail regions.
- Comment documents expected detection path: post-convert check should catch oversized/invalid inline extents if conversion miscalculates boundaries.
- Script is concise and delegation-heavy; most semantics are inherited from shared harness functions, so understanding `common.convert` is useful for deeper debugging.
