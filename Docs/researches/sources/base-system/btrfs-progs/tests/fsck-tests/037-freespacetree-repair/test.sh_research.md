# Research: `sources/base-system/btrfs-progs/tests/fsck-tests/037-freespacetree-repair/test.sh`

## Purpose
This test validates `btrfs check` repair behavior for corrupted free-space-tree (FST) metadata in two representations:
- `FREE_SPACE_BITMAP`
- `FREE_SPACE_EXTENT`

It intentionally corrupts one FST item of each type, then asserts filesystem repairability via `check_image`.

## Important Symbols and Config
- `source "$TEST_TOP/common"`: imports shared fsck test framework helpers and env.
- `setup_root_helper`, `prepare_test_dev 256M`: initializes privileged execution and a 256 MiB test block device.
- Prereq checks:
  - `check_prereq btrfs`, `check_prereq mkfs.btrfs`
  - `check_global_prereq grep tail head cut`
- Kernel feature gate:
  - `/sys/fs/btrfs/features/free_space_tree` must exist; otherwise test is skipped.
- Filesystem setup:
  - `run_check_mkfs_test_dev -n 4k`
  - initial mount uses `-oclear_cache,space_cache=v2` to force free-space-tree behavior.
- Core helper function: `corrupt_fst_item(type)`
  - Resolves target key fields (`objectid`, `offset`) by parsing:
    - `btrfs inspect-internal dump-tree -t 10 "$TEST_DEV"`
  - Item type mapping for corruption tool:
    - bitmap => `type=200`
    - extent => `type=199`
  - Corruption action:
    - `"$INTERNAL_BIN/btrfs-corrupt-block" -r 10 -K "$objectid,$type,$offset" -f offset "$TEST_DEV"`
- Workload shaping:
  - many 4 KiB files created in nested loops with backgrounded `fallocate` calls to populate FST.
  - later `rm -rf file.*` + `fallocate -l 50m file` to alter free-space layout and induce extent-style records.

## Dependencies
Runtime/tool dependencies:
- `btrfs` CLI and `mkfs.btrfs`
- internal test binary: `btrfs-corrupt-block`
- shell utilities: `grep`, `tail`, `head`, `cut`
- mounted `/sys/fs/btrfs/features` interface from kernel

Framework/environment dependencies from `common`:
- `run_check`, `check_image`, `run_check_mount_test_dev`, `run_check_umount_test_dev`, `_log`, `_log_skipped`, `_fail`, `_not_run`
- variables such as `TEST_DEV`, `TEST_MNT`, `TOP`, `INTERNAL_BIN`, `SUDO_HELPER`

## Integration Role
This is an fsck regression/integration test in `btrfs-progs` that exercises end-to-end behavior across:
1. kernel free-space-tree feature support,
2. userspace metadata inspection,
3. deliberate metadata corruption,
4. fsck repair verification.

It covers both bitmap-backed and extent-backed FST records, broadening repair-path confidence.

## Risks and Edge Cases
- Test behavior depends on kernel semantics and a specific patch level (noted in header comment), so older kernels may skip parts or produce non-reproducible outcomes.
- Metadata target extraction uses text parsing + `tail/head`; output format drift in `dump-tree` could break key selection.
- Background `fallocate` fan-out may stress slower/limited environments and can increase timing variance.
- Numeric constants `199/200` are implicit item-type encodings; if internal encodings change, corruption target type may become invalid.

## Study Notes
- Tree `-t 10` corresponds to the free-space-tree root used for selecting corruption candidates.
- The script intentionally picks a near-last matching item (`tail -2 | head -1`) rather than the absolute last; likely to avoid unstable trailing entries.
- Skip behavior is explicit and informative for both missing kernel feature and missing candidate item types.
