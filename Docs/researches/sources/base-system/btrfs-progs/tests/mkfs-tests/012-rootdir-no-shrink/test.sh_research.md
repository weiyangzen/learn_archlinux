# Research: sources/base-system/btrfs-progs/tests/mkfs-tests/012-rootdir-no-shrink/test.sh

Source group: `group-001105-5b55c8aceea6`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/base-system/btrfs-progs/tests/mkfs-tests/012-rootdir-no-shrink/test.sh`

### Purpose
Regression test for `mkfs.btrfs --rootdir` sizing behavior:
- Verifies default `--rootdir` path **does not shrink** the filesystem.
- Verifies explicit `--shrink` path **does shrink** enough that a large write fails.

### Important symbols / configuration
- `fs_size=$((512 * 1024 * 1024))`: test device size is 512 MiB.
- `bs=$((1024 * 1024))`: `dd` block size is 1 MiB.
- `tmp=$(_mktemp_dir mkfs-rootdir)`: temp rootdir used for mkfs input tree.
- `prepare_test_dev "$fs_size"`: creates/initializes test block device.
- Two mkfs modes:
  - No-shrink: `run_check_mkfs_test_dev --rootdir "$tmp"`
  - Shrink: `run_check_mkfs_test_dev --rootdir "$tmp" --shrink`

### Dependencies
- Test harness from `source "$TEST_TOP/common"`:
  - Functions like `run_check_*`, `run_mustfail`, `prepare_test_dev`, mount/umount helpers.
  - Variables like `TEST_MNT`, `SUDO_HELPER`.
- External tools: `mkfs.btrfs`, `dd`, mount/umount stack.
- Privilege setup via `setup_root_helper`.

### Integration role
This test sits in mkfs test coverage and validates a specific CLI contract:
- `--rootdir` alone should preserve usable capacity.
- `--shrink` should reduce resulting FS capacity enough to trigger write failure under this workload.
It helps catch regressions in mkfs sizing logic around rootdir population/shrink heuristics.

### Risks / fragility
- Assumes “write half of nominal FS size” is a reliable pass/fail threshold.
- Failure mode in shrink path is indirect (expects `dd` failure), so changes in allocation/metadata overhead could affect sensitivity.
- Uses `/dev/zero` sequential write; behavior depends on actual writable free space after mkfs/mount, not explicit free-space query.

### Study notes
- Test structure is symmetric: mkfs → mount → write probe → umount, repeated for both modes.
- `run_mustfail` label (`"mkfs.btrfs for shrink rootdir"`) indicates intent: failure is expected and treated as success.
- Cleanup is explicit (`rm -rf -- "$tmp"`), keeping test artifacts isolated.

