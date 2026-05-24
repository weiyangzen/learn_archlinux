# Research: sources/base-system/btrfs-progs/tests/mkfs-tests/017-small-backing-size-thin-provision-device/test.sh

Source group: `group-001110-79d217fffda8`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/base-system/btrfs-progs/tests/mkfs-tests/017-small-backing-size-thin-provision-device/test.sh`

### Purpose
Validates that `mkfs.btrfs` **fails** on a device-mapper thin volume whose **virtual size is huge (1T)** but whose **actual backing data space is tiny (1M)**. This guards against accepting misleadingly large thin-provisioned block devices.

### Important symbols / configuration
- Test harness/bootstrap:
  - `source "$TEST_TOP/common"`
  - `check_prereq mkfs.btrfs`, `check_global_prereq udevadm`
  - `check_dm_target_support linear`, `check_dm_target_support thin thin-pool`
  - `setup_root_helper`, `prepare_test_dev`
- DM device names/paths:
  - `DMTHIN_DATA_*`, `DMTHIN_META_*`, `DMTHIN_POOL_*`, `DMTHIN_VOL_*`
- Sizes:
  - `sector_size=512`
  - `data_dev_size=1M` (in sectors)
  - `virtual_size=1T` (in sectors)
  - `cluster_size=1024` sectors (512 KiB block for thin-pool)
  - `low_water` derived from 100M threshold
- Metadata sizing logic:
  - `meta_dev_size=$((48 * data_dev_size / cluster_size))`
  - clamped to minimum `4096` sectors (2 MiB), matching inline kernel-doc guidance.
- Core assertion:
  - `run_mustfail ... "$TOP/mkfs.btrfs" -K -f "$DMTHIN_VOL_DEV"`
  - `-K` disables initial discard to ensure failure is tied to small backing capacity handling, not discard behavior.

### Dependencies
- Runtime tools: `mkfs.btrfs`, `udevadm`, `dmsetup`, `losetup`, `truncate`, `dd`, standard shell.
- Kernel/device-mapper targets: `linear`, `thin`, `thin-pool`.
- Test framework functions from `common`: `run_check`, `run_check_stdout`, `run_mustfail`, `run_mayfail`, `_mktemp_local`, `_fail`, etc.
- Privilege model via `$SUDO_HELPER`.

### Integration role
Part of `mkfs-tests`; this is a negative-path regression/safety test for mkfs-on-thin setups. It verifies mkfs does not trust virtual geometry alone when physical allocatable space is insufficient.

### Risks / fragility
- Cleanup robustness: `dmthin_cleanup` removes DM devices in dependency order, but errors in setup could still leave partial mappings or loop devices.
- `pool_id=$RANDOM` is lightweight and could theoretically collide across runs if stale state exists.
- Environmental sensitivity: requires DM thin provisioning support and appropriate privileges; failures may reflect host capability rather than mkfs logic.
- Size/unit arithmetic is sector-based; accidental edits to constants can silently change test semantics.

### Study notes
- Good reference for constructing a synthetic thin-pool stack with minimal backing file + loop device.
- Demonstrates metadata sizing heuristic and minimum metadata floor for thin-pool creation.
- Shows explicit test intent separation: disable discard (`-K`) so expected failure targets thin backing-size constraints.

