# Research: sources/base-system/btrfs-progs/tests/cli-tests/017-fi-show-missing/test.sh

## Purpose
This CLI test verifies that `btrfs filesystem show` reports the specific missing device (`devid 2`) when a multi-device filesystem is mounted in degraded mode after one device path disappears.

## Important Symbols and Config
- `source "$TEST_TOP/common"`: imports shared test harness helpers and environment.
- `check_prereq mkfs.btrfs` / `check_prereq btrfs`: hard prerequisite gates for required binaries.
- `setup_loopdevs 2`, `prepare_loopdevs`: provisions two loop devices for a controlled multi-device test setup.
- `dev1=${loopdevs[1]}`, `dev2=${loopdevs[2]}`: captures per-device paths from harness-managed array.
- `mkfs.btrfs -f -d raid1 "${loopdevs[@]}"`: builds a two-device RAID1 filesystem.
- `mv "$dev2" /dev/loop-non-existent`: simulates a missing block device by changing node path.
- `mount -o degraded "$dev1" "$TEST_MNT"`: mounts with one available device.
- Assertion pipeline:
  - `btrfs filesystem show "$TEST_MNT"`
  - `grep -q -e "devid[[:space:]]\+2.*MISSING"`
- `_fail "didn't find exact missing device"`: explicit failure if missing-device line is not present.

## Dependencies
- Test harness from `tests/common` (via `$TEST_TOP/common`): `run_check`, `run_check_stdout`, `_fail`, loop-device helpers, and environment vars (`$TOP`, `$TEST_MNT`, `$SUDO_HELPER`).
- External tools: `mkfs.btrfs`, `btrfs`, `mount`, `umount`, `mv`, `grep`.
- Kernel/system support for loop devices and degraded Btrfs mount.

## Integration Role
This is a regression/behavioral CLI test in the btrfs-progs test suite. It protects user-facing diagnostics quality by ensuring degraded mounts expose the exact missing `devid`, not only generic missing-device status.

## Risks and Edge Cases
- Relies on stable loop device ordering (`loopdevs[1]`, `[2]`) from harness contract.
- Uses a fixed temp path (`/dev/loop-non-existent`); concurrent tests or leftovers could collide.
- Grep pattern depends on output format containing `devid` and `MISSING` in expected order.
- `cond_wait_for_loopdevs` is critical to avoid races after renaming the device node.

## Study Notes
- The test simulates "missing" by device-node path disappearance, not by removing underlying storage content.
- Recovery path is included: node renamed back, filesystem unmounted, then loop devices cleaned up.
- Key assertion target is specificity (`devid 2`), which validates actionable diagnostics for operators.
