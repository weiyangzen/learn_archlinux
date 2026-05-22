# Research: sources/base-system/btrfs-progs/tests/misc-tests/030-missing-device-image/test.sh

## Purpose
This test verifies that `btrfs-image` can still dump an image from a two-device RAID1 filesystem after one member is made unavailable (simulated by wiping filesystem signatures).

## Important Symbols and Configuration
- `source "$TEST_TOP/common"`: imports the shared btrfs test harness.
- `check_prereq btrfs-image|mkfs.btrfs|btrfs`: skips/fails early if required tools are unavailable.
- `setup_loopdevs 2`, `prepare_loopdevs`: provisions two loop devices.
- `dev1`, `dev2`: local aliases for `loopdevs[1]` and `loopdevs[2]`.
- `test_missing()`: core test function parameterized by missing device index (`1` or `2`).
- `mkfs.btrfs -f -d raid1 -m raid1`: creates mirrored data/metadata profile.
- `dd` writes (`10M` + `4k x 1000`): ensures real allocation/metadata activity before imaging.
- `wipefs -fa "$bad_dev"`: simulates a missing/invalid member device.
- `btrfs-image "$good_dev" /dev/null`: assertion is success exit status; output is intentionally discarded.

## Dependencies
- Harness functions/vars from `tests/common` via `$TEST_TOP/common`: `run_check`, `cond_wait_for_loopdevs`, `$SUDO_HELPER`, `$TOP`, `$TEST_MNT`, loopdev lifecycle helpers.
- System/tools: loop device support, `mount`, `umount`, `dd`, `wipefs`, and btrfs utilities.
- Privileged operations are mediated by `setup_root_helper` and `$SUDO_HELPER`.

## Integration Role
- Resides in `btrfs-progs` misc tests as a regression guard for degraded RAID1 imaging.
- Exercises both degraded permutations (`test_missing 1` and `test_missing 2`) so either device loss path is validated.
- Protects against regressions where `btrfs-image` incorrectly requires all original devices to remain intact.

## Risks
- Header states only space cache v2 is supported; this narrows behavior coverage.
- The failure model is signature wipe, not full spectrum device-failure behavior (I/O errors, intermittent faults, transport reset).
- Test validates command success, not semantic correctness of produced image content.
- Fixed small write pattern may miss edge metadata layouts (heavy snapshot/subvolume churn, balance, mixed profiles).

## Study Notes
- `good_num=$((3 - $bad_num))` is a concise two-device index switch.
- `run_check` enforces fail-fast semantics, so each command doubles as assertion.
- Cleanup is explicit with `cleanup_loopdevs`, reinforcing test isolation expectations.
