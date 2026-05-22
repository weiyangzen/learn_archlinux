# Research: `sources/base-system/btrfs-progs/tests/misc-tests/034-metadata-uuid/test.sh`

## Purpose
- End-to-end regression script for Btrfs `METADATA_UUID` behavior, including:
  - `btrfstune` option constraints
  - superblock representation correctness
  - image backup/restore retention (`btrfs-image`)
  - multi-device failure-recovery with mixed/stale FSID-change states

## Important symbols and config
- Environment/harness: `source "$TEST_TOP/common"`, `setup_root_helper`, `prepare_test_dev`, `run_check*` helpers.
- Prerequisite gates: `mkfs.btrfs`, `btrfs`, `btrfstune`, `btrfs-image`, global `udevadm`, and kernel feature check `/sys/fs/btrfs/features/metadata_uuid`.
- Key helpers:
  - `has_metadata_uuid_flag`, `read_fsid`, `read_metadata_uuid`
  - state validators: `check_inprogress_flag`, `check_completed`, `check_flag_cleared`
  - composed checks: `check_multi_fsid_change`, `check_multi_fsid_unchanged`
  - fixture executor: `failure_recovery_progs` (extract images, attach loops, run transition, assert state, cleanup)

## Dependencies
- Strong dependency on btrfs-progs test framework (`common` functions and global vars such as `TOP`, `TEST_DEV`, `SUDO_HELPER`).
- Uses system tools: `losetup`, `udevadm`, shell utilities (`grep`, `awk`, `head`, `rm`).
- Uses local fixture set `disk1.raw.xz` ... `disk8.raw.xz`.

## Integration role
- Exercises command-line interfaces and compatibility semantics directly against real filesystem images.
- Acts as a guard for nuanced upgrade/recovery logic where device scan order and partial transactions matter.

## Risks and study notes
- Comment typo (`whicever`) is harmless but indicates this is handcrafted test logic.
- Reliance on text parsing from `dump-super` can be brittle if output format changes.
- Uses `/tmp/test-img.dump`; concurrent test execution could collide if isolation is weak.
- Coverage appears strong for multi-device order sensitivity and rollback/return-to-original-FSID cases.
