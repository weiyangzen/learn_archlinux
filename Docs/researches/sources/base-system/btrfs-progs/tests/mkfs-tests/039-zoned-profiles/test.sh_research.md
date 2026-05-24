# Research: sources/base-system/btrfs-progs/tests/mkfs-tests/039-zoned-profiles/test.sh

Source group: `group-001132-1d87e07dfb7a`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/base-system/btrfs-progs/tests/mkfs-tests/039-zoned-profiles/test.sh`

**Purpose**
- Exercises `mkfs.btrfs` profile combinations specifically on **zoned block devices** (null_blk-backed), extending the basic profile test coverage to zoned behavior.
- Verifies not just mkfs success, but post-format consistency via `btrfs check`, mount/read paths, and usage reporting.

**Important symbols / configuration**
- Environment/bootstrap:
  - `source "$TEST_TOP/common"`: pulls shared test framework helpers.
  - `check_prereq mkfs.btrfs`, `check_prereq btrfs`, `check_global_prereq blkzone`.
  - `setup_root_helper` for privileged commands.
- Device setup:
  - `setup_nullbdevs 4 128 4`: creates 4 null block devices, each 128M, 4M zones.
  - `prepare_nullbdevs`; primary device alias `dev1=${nullb_devs[1]}`.
- Core helpers:
  - `test_do_mkfs()`: runs mkfs (`-f`), then fails if `btrfs check` emits warnings.
  - `test_get_info()`: validates superblock dump, check, mounts RO, runs `filesystem df/usage` and `device usage`, and ensures no “Multiple block group profiles detected”.
  - `test_mkfs_single()` / `test_mkfs_multi()` wrap single vs multi-device invocations.
- Feature gates:
  - Runs advanced profile tests only if `_test_config "EXPERIMENTAL"` and `/sys/fs/btrfs/features/raid_stripe_tree` exist.
  - `raid1c3/raid1c4` mount tests additionally gated on `/sys/fs/btrfs/features/raid1c34`.

**Dependencies**
- Userland tools: `mkfs.btrfs`, `btrfs`, `blkzone`, mount/umount, grep.
- Kernel/runtime support:
  - null_blk zoned devices.
  - btrfs feature files in `/sys/fs/btrfs/features/*`.
- Test framework functions from `common` (`run_check`, `run_check_stdout`, `_mktemp`, `_fail`, `_log`, etc.).

**Integration role**
- Part of btrfs-progs mkfs test suite; contributes zoned-specific regression coverage for profile handling, including standard and some non-standard profile/device-count combinations.
- Connects mkfs behavior with kernel mount-time behavior and reporting tools, catching mismatches that pure mkfs tests might miss.

**Risks / fragile points**
- Explicitly documents a kernel quirk (SINGLE vs single-device RAID0 handling) and mitigates with `wait_for_nullbdevs`; still potentially timing-sensitive.
- Warning-based failure (`grep -iq warning`) may be brittle if warning text semantics change.
- Conditional feature-gated paths can hide failures on systems lacking those kernel features (reduced effective coverage).

**Study notes**
- This script is useful for understanding how btrfs-progs tests combine:
  - synthetic zoned devices,
  - mkfs profile matrix testing,
  - runtime mount/readback validation,
  - and feature probing via `/sys/fs/btrfs/features`.
- Non-standard cases at the end (single-device `raid0`, two-device `raid10`) are intentional compatibility probes, not expected mainstream configs.

