# Research: sources/base-system/btrfs-progs/tests/mkfs-tests/005-long-device-name-for-ssd/test.sh

Source group: `group-001098-ec6dda4dd9ad`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/base-system/btrfs-progs/tests/mkfs-tests/005-long-device-name-for-ssd/test.sh`

### Purpose
Regression test for `mkfs.btrfs` SSD auto-detection when the block device name is very long (device-mapper path under `/dev/mapper/...`). It verifies that long mapper names do not break SSD detection logic.

### Important symbols / configuration
- `check_prereq mkfs.btrfs`, `check_global_prereq udevadm`, `check_dm_target_support linear`: hard prerequisites.
- `setup_root_helper`, `prepare_test_dev`: test harness setup (root/sudo and device prep).
- `rand`: 4-char randomized suffix to avoid mapper-name collisions across runs.
- `dmname` / `dmdev`: intentionally long DM device name and path.
- `_mktemp_local img 2g`: creates backing image file.
- `losetup --find --show img` + `dmsetup create ... linear`: builds loop-backed linear DM block device.
- `udevadm settle`: waits for device node creation/uevents.
- `rot="/sys/class/block/$base/queue/rotational"` then `echo 0 > rotational`: forces SSD-like non-rotational flag.
- Main assertion:
  - `mkfs.btrfs -f ... "$dmdev"` output must match `SSD detected:.*yes`.
  - Followed by `btrfs inspect-internal dump-super "$dmdev"` sanity/readability check.
- Cleanup: `dmsetup remove`, `losetup -d`, zero/truncate/remove `img`.

### Dependencies
- External tools: `mkfs.btrfs`, `btrfs`, `udevadm`, `dmsetup`, `losetup`, `tee`, `readlink`, `basename`, `grep`, `truncate`.
- Kernel/userspace features: loop devices, device-mapper `linear` target, writable sysfs rotational queue attribute.
- Test framework functions from `"$TEST_TOP/common"`: `run_check`, `run_check_stdout`, `run_mayfail`, `_fail`, `_not_run`, etc.

### Integration role
Part of `btrfs-progs` mkfs test suite; specifically guards parsing/detection paths that consume block device metadata and names. Helps prevent regressions where path length or mapper naming affects SSD detection in mkfs behavior.

### Risks / edge cases
- Sysfs write to `queue/rotational` may be restricted or ignored on some kernels/device stacks.
- Udev timing races despite `udevadm settle` can still cause flakiness.
- Random suffix reduces but does not mathematically eliminate name collision risk.
- `grep` relies on stable mkfs output text (`SSD detected:.*yes`), so message format changes can break test without functional regression.
- Cleanup is mostly robust, but partial failures could leave stale loop/DM devices.

### Study notes
- The test validates behavior via user-visible mkfs output, not direct superblock feature bit assertions.
- Long-name stress is focused on DM mapper name length, not filesystem label/UUID length.
- Good example of combining synthetic block-stack construction (loop + DM) with sysfs trait forcing to emulate SSD semantics deterministically.

