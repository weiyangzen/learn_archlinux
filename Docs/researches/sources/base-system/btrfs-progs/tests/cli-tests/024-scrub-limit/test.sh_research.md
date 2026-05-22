# Research: sources/base-system/btrfs-progs/tests/cli-tests/024-scrub-limit/test.sh

## Purpose
This CLI test validates `btrfs scrub limit` behavior on a multi-device Btrfs filesystem. It checks both direct sysfs writes (`scrub_speed_max`) and command-level limit management (`-d`, `-a`, `-l`) on a RAID1 test setup.

## Important Symbols / Config
- `source "$TEST_TOP/common"`: imports shared test harness helpers.
- `setup_loopdevs 4`, `prepare_loopdevs`: provisions four loop devices for isolated testing.
- `fsid="13411a59-ccea-4296-a6f8-1446ccf8c9be"`: fixed filesystem UUID to build stable sysfs path.
- `sysfs="/sys/fs/btrfs/<fsid>"`: root for per-device scrub limit files.
- `support=true`: feature gate that flips false when `scrub_speed_max` is unavailable.
- `run_check ...`: common assertion wrapper used for all critical commands.
- `run_check "$TOP/btrfs" scrub limit "$TEST_MNT"`: readback/verification calls.

## Dependencies
- Test harness functions/vars from `tests/common` (via `$TEST_TOP/common`), including:
  - `setup_root_helper`, `setup_loopdevs`, `prepare_loopdevs`, `run_check_mount_test_dev`, `run_check_umount_test_dev`, `cleanup_loopdevs`, `_fail`, `_log`.
- Binaries/scripts expected in harness env:
  - `$TOP/mkfs.btrfs`
  - `$TOP/btrfs`
  - `$SUDO_HELPER`, `tee`, `cat`
- Kernel sysfs exposure under `/sys/fs/btrfs/<fsid>/devinfo/*/scrub_speed_max`.

## Integration Role
- Lives in `btrfs-progs/tests/cli-tests`, so it is an end-to-end CLI regression test.
- Exercises compatibility path where sysfs speed files may not exist: it still asserts `btrfs scrub limit <mnt>` works in “unlimited/equivalent default” mode.
- Verifies per-device and all-device limit setting interfaces, then reads limits back through the command output path.

## Risks / Edge Cases
- If `scrub_speed_max` files are missing, script sets `support=false` and intentionally skips the rest; this prevents false failures but may reduce feature coverage on older kernels.
- Uses a hardcoded UUID; deterministic for sysfs lookup but assumes no collision in test environment.
- Relies on shell globbing and sysfs directory shape (`devinfo/*`), which can fail if kernel layout changes.
- Uses `cd` into sysfs and iterates raw entries; malformed or unexpected entries could break per-device `-d` calls.

## Study Notes
- Test sequence:
  1. Create RAID1 filesystem on 4 loop devices with fixed UUID.
  2. Mount test device.
  3. Attempt direct sysfs writes of `10m` for each device’s `scrub_speed_max`.
  4. Read limits via `btrfs scrub limit <mnt>`.
  5. If supported, set per-device limits to `20m` using `-d <devid>`.
  6. Set all-device limit to `30m` via `-a -l`.
  7. Unmount and cleanup loop devices.
- The comment “The rest of the test would fail” indicates kernel-feature gating is deliberate, not accidental early exit.
