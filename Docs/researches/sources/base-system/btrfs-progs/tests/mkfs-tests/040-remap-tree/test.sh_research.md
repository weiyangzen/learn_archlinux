# Research: sources/base-system/btrfs-progs/tests/mkfs-tests/040-remap-tree/test.sh

Source group: `group-001133-9b2b3bb65e8a`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/base-system/btrfs-progs/tests/mkfs-tests/040-remap-tree/test.sh`

### Purpose
Regression/coverage test for `mkfs.btrfs -O remap-tree` across block-group profile combinations (single-device and multi-device), with post-mkfs validation that metadata/chunk layout is clean and mountable.

### Important symbols and configuration
- `source "$TEST_TOP/common"`: pulls shared test harness helpers and globals.
- `check_prereq mkfs.btrfs` / `check_prereq btrfs`: requires both binaries.
- `_not_run "btrfs check support for remap-tree missing"`: hard skip marker for environments lacking `btrfs check` support.
- Loop setup:
  - `setup_loopdevs 4`, `prepare_loopdevs`
  - `dev1=${loopdevs[1]}` used as primary validation target.
- `test_do_mkfs()`:
  - runs `mkfs.btrfs -f -O remap-tree ...`
  - immediately runs `btrfs check` and fails on any `warning` (case-insensitive grep).
- `test_get_info()`:
  - `inspect-internal dump-super`, `btrfs check`
  - mounts read-only, runs `btrfs filesystem df`, asserts absence of `Multiple block group profiles detected`
  - also runs `filesystem usage` and `device usage`, then unmounts.
- Profile matrix:
  - Always: default, `single/single`, `single/dup` on single; default and `single/single` on multi.
  - Experimental-gated (`_test_config "EXPERIMENTAL"` and `/sys/fs/btrfs/features/remap_tree`): adds `dup`, `raid0/1/10/5/6`, `raid1c3/raid1c4`, plus non-standard device/profile combos.
  - `raid1c34` gated by `/sys/fs/btrfs/features/raid1c34`; if absent, mkfs+check only (no mount test).

### Dependencies
- Test harness functions from `common`: `run_check`, `run_check_stdout`, `_mktemp`, `_fail`, `_log`, `_test_config`, loopdev/root helper setup/cleanup.
- System/runtime:
  - loop devices
  - root/sudo helper
  - kernel sysfs feature flags under `/sys/fs/btrfs/features/*`
- Tools under `$TOP`: `mkfs.btrfs`, `btrfs`.

### Integration role
Part of mkfs test suite validating remap-tree behavior against profile combinations, especially checking that temporary chunk/profile artifacts are cleaned up and filesystem remains check/mount/usage-report clean.

### Risks / fragility
- Indexing starts at `loopdevs[1]`; assumes harness array convention.
- `grep -iq warning` may flag benign wording changes in `btrfs check` output.
- Sysfs feature-file checks are environment/kernel dependent; coverage varies by host.
- `_not_run` suggests this test may be intentionally disabled in some builds unless prerequisite support lands.

### Study notes
- This test is explicitly derived from `mkfs-tests/039-zoned-profiles`, so behavior parity/comparison there is relevant.
- Key assertion is not just mkfs success, but absence of mixed-profile residue (`Multiple block group profiles detected`) after mount+df.
- Non-standard combos are included to ensure remap-tree path does not regress on unusual profile/device count scenarios.

