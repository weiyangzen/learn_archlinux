# Research: sources/base-system/btrfs-progs/tests/misc-tests/006-image-on-missing-device/test.sh

## Purpose
This test validates that `btrfs-image` behaves safely when a multi-device Btrfs filesystem loses one device. It specifically checks for non-hanging behavior (no infinite loop) and accepts expected image-dump failure on degraded storage.

## Important Symbols and Config
- `source "$TEST_TOP/common"`: imports the btrfs-progs test harness utilities and shared environment.
- `check_prereq btrfs-image|mkfs.btrfs|btrfs`: hard preconditions for required binaries.
- `setup_root_helper`: configures privileged command execution via `$SUDO_HELPER`.
- `test_image_dump()`: runs `btrfs check` on `dev1`, then runs `btrfs-image dev1 /tmp/test-img.dump` via `run_mayfail`.
- `test_run()`: creates RAID1 data+metadata FS, mounts it, writes files (`dd`) to force extent layout across devices, unmounts, then re-runs image dump before and after simulated device loss.
- Device-loss simulation:
- `wipefs -a "$dev2"`
- `losetup -d "$dev2"`
- `unset loopdevs[2]`
- Loopback lifecycle: `setup_loopdevs 2`, `prepare_loopdevs`, `cleanup_loopdevs`.

## Dependencies
- Test harness from `tests/common` (via `$TEST_TOP/common`), including helpers: `run_check`, `run_mayfail`, loopdev setup/teardown, and mount path variables.
- System/userland tools: `losetup`, `mount`, `umount`, `dd`, `wipefs`.
- Btrfs tools under test: `btrfs`, `mkfs.btrfs`, `btrfs-image` (likely from `$TOP/...` build outputs).

## Integration Role
- Belongs to btrfs-progs miscellaneous test suite (`tests/misc-tests`).
- Exercises a regression-sensitive failure path: degraded RAID1 metadata/data visibility and image extraction behavior.
- Provides CI signal that `btrfs-image` terminates even when storage topology is incomplete.

## Risks and Edge Cases
- Uses fixed output path `/tmp/test-img.dump`; parallel test execution may conflict if isolation is weak.
- Relies on loop-device timing (`cond_wait_for_loopdevs`) and privileged operations; flaky environments can cause nondeterministic failures.
- `run_mayfail btrfs-image` intentionally tolerates failure; this may mask unexpected error-mode changes unless logs are inspected.
- Device removal is simulated at loop layer; real hardware fault semantics may differ.

## Study Notes
- The core assertion is behavioral safety (termination), not successful image creation.
- Pre-removal and post-removal `btrfs filesystem show` calls act as sanity checkpoints for topology transitions.
- Writing both 1 MiB and 4 KiB block patterns increases chances that both RAID1 devices are needed during reads, making missing-device behavior testable.
