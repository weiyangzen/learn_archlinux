# Research: sources/base-system/btrfs-progs/tests/mkfs-tests/043-rootdir-reflink/test.sh

Source group: `group-001136-778a661c5fd7`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/base-system/btrfs-progs/tests/mkfs-tests/043-rootdir-reflink/test.sh`

### Purpose
Validates that `mkfs.btrfs --rootdir` produces a correct filesystem image both with and without `--reflink`, and that file data/layout edge cases are preserved.

### Important symbols and configuration
- `source "$TEST_TOP/common"`: pulls in shared test harness helpers/variables.
- Prereq gates: `check_prereq mkfs.btrfs`, `check_prereq btrfs`.
- Privileged setup: `setup_root_helper`, `prepare_test_dev`.
- Mount option: `run_check_mount_test_dev -o max_inline=0` disables inline extents on the staging FS so source files are read from regular extents.
- Local function `verify_fs_image()`:
  - mounts generated image at `"$TEST_MNT/rootdir"`,
  - checks hashes via `md5sum -c`,
  - unmounts,
  - runs `btrfs check --check-data-csum`,
  - runs `udevadm settle` (may fail) to avoid loop-device teardown races.
- Test data generated in source rootdir:
  - `aligned` (16 MiB) for aligned block handling,
  - `multi_block_unaligned` (65 KiB) for mixed full+partial block handling,
  - `partial_block` (2 KiB) for small/inlined-content path,
  - `hole` sparse file (`truncate -s 37k`).
- Two mkfs invocations compared:
  - with `--reflink --rootdir`,
  - with `--rootdir` only.

### Dependencies
- External binaries: `mkfs.btrfs`, `btrfs`, `dd`, `truncate`, `find`, `md5sum`, `mount`, `umount`, `sync`, `udevadm`.
- Harness-provided wrappers: `run_check`, `run_check_stdout`, `run_mayfail`, `run_check_mkfs_test_dev`, `run_check_mount_test_dev`.
- Requires sudo/root helper path via `$SUDO_HELPER`.

### Integration role
Part of `mkfs-tests`; specifically regression/behavior coverage for rootdir population logic and reflink-copy path in image creation. It checks end-to-end correctness (content + checksum validation) rather than only command success.

### Risks / fragility
- Random data generation (`/dev/urandom`) is deterministic only via stored MD5 in same run, so not cross-run reproducibility sensitive but runtime cost exists.
- Privilege, loop device, and udev timing can cause environmental flakes; `udevadm settle` mitigation is explicitly included.
- Reusing `"$TEST_MNT/rootdir"` as both source directory and image mountpoint relies on strict mount/unmount sequencing.

### Study notes
- `max_inline=0` on the staging filesystem is intentional to shape source file extent layout before `mkfs --rootdir`.
- Sparse file coverage (`hole`) ensures hole handling is exercised, not just plain data extents.
- The same validation routine for reflink and non-reflink paths makes this an A/B parity test for output correctness.

