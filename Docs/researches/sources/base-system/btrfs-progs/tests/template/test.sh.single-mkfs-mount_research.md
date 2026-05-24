# Research: sources/base-system/btrfs-progs/tests/template/test.sh.single-mkfs-mount

Source group: `group-001137-9f005cddb48b`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/base-system/btrfs-progs/tests/template/test.sh.check-all-images`

**Purpose**
- Template smoke test that runs `btrfs check --readonly` across all test images discovered by shared test harness logic.

**Important symbols/config**
- `source "$TEST_TOP/common"`: imports shared test framework functions/vars.
- `check_image()`: callback wrapper invoking `run_check "$TOP/btrfs" check --readonly "$1"`.
- `check_all_images`: framework function (defined in `common`) that likely enumerates images and calls `check_image`.

**Dependencies**
- Bash + test harness (`$TEST_TOP/common`).
- Built `btrfs` binary at `$TOP/btrfs`.
- Image discovery mechanism in harness.

**Integration role**
- Acts as a generic validation pass for filesystem image fixtures, ensuring metadata consistency checks are non-destructive (`--readonly`).

**Risks**
- Behavior depends heavily on undocumented harness contracts (`check_all_images` callback semantics).
- If `$TOP/btrfs` points to wrong binary or host tool mismatch, results may be misleading.
- Read-only check avoids mutation but may still be time-consuming on large/corrupt fixtures.

**Study notes**
- Confirm how `check_all_images` locates images and handles failures (first-fail vs aggregate).
- Check whether `run_check` enforces exit-code expectations and logs command output consistently.

---

### `sources/base-system/btrfs-progs/tests/template/test.sh.multi-mkfs-mount`

**Purpose**
- End-to-end template for creating a 4-device RAID1 Btrfs filesystem, mounting it, doing a write, and unmounting.

**Important symbols/config**
- `setup_root_helper`: configures privilege escalation (`$SUDO_HELPER`).
- `setup_loopdevs 4` + `prepare_loopdevs`: allocates four loopback devices in `loopdevs`.
- `run_check ... mkfs.btrfs -f -d raid1 -m raid1 "${loopdevs[@]}"`: creates multi-device fs with RAID1 data+metadata.
- `run_check_mount_test_dev` / `run_check_umount_test_dev`: mount lifecycle helpers.
- `dd if=/dev/zero ... count=1`: minimal write validation.
- `cleanup_loopdevs`: teardown.

**Dependencies**
- Harness functions from `$TEST_TOP/common`.
- `mkfs.btrfs` at `$TOP/mkfs.btrfs`.
- Root privileges/sudo helper, loop device support, mount support.

**Integration role**
- Validates core multi-device provisioning path in CI templates: mkfs options, mountability, and basic write path.

**Risks**
- `TEST_DEV=${loopdevs[1]}` is set but unused in this snippet; potential stale pattern or implicit dependency in helper functions.
- RAID profile support may vary by kernel/userspace version; can cause environment-sensitive failures.
- Cleanup reliability is critical; leaked loop devices can cascade failures in later tests.

**Study notes**
- Verify whether `run_check_mount_test_dev` infers target from `TEST_DEV` or from prior state.
- Check if write test should include readback/fsync for stronger validation.

---

### `sources/base-system/btrfs-progs/tests/template/test.sh.single-mkfs-mount`

**Purpose**
- Basic single-device mkfs/mount/write/unmount sanity template.

**Important symbols/config**
- `setup_root_helper`: prepares privileged command execution.
- `prepare_test_dev`: provisions one test block device/image.
- `run_check_mkfs_test_dev`: creates filesystem on prepared device.
- `run_check_mount_test_dev` + `run_check_umount_test_dev`: mount cycle.
- `dd ... "$TEST_MNT"/file bs=1M count=1`: minimal writable mount assertion.

**Dependencies**
- Shared harness from `$TEST_TOP/common`.
- Privileged mount/mkfs operations and writable mountpoint `$TEST_MNT`.

**Integration role**
- Lowest-complexity filesystem lifecycle test; likely foundational template for quick regression detection.

**Risks**
- Only verifies shallow correctness (mkfs succeeds, mount works, one write succeeds); does not validate readback, checksumming behavior, or persistence after remount.
- Privilege and mount namespace assumptions may make failures environment-specific.

**Study notes**
- Compare with multi-device variant to map reusable helper contracts.
- If extending coverage, add readback/remount checks while keeping runtime small.

