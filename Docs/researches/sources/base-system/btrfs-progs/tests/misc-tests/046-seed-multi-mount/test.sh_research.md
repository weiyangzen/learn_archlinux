# Research: sources/base-system/btrfs-progs/tests/misc-tests/046-seed-multi-mount/test.sh

## Purpose
This shell test validates that one Btrfs seeding device can be reused to create multiple independent sprout filesystems, each mounted and modified through a different added device. It also checks read-only behavior of the seed mount, writable transition after sprouting, data persistence across remount/mount-by-device flows, and compatibility behavior around kernel v6.17 block-device holder constraints.

## Important Symbols and Config
- `source "$TEST_TOP/common"`: imports the btrfs-progs test harness utilities.
- `check_prereq btrfs-image|mkfs.btrfs|btrfs`: ensures required binaries exist.
- `setup_root_helper`, `setup_loopdevs 6`, `prepare_loopdevs`: establish privileged helper and six loop devices.
- `TEST_DEV`, `TEST_MNT`, `loopdevs[]`: core harness variables controlling target block device and mountpoint.
- `run_check_mkfs_test_dev -L BTRFS-TESTS-SEED`: creates initial seed filesystem label.
- `"$TOP/btrfstune" -S 1 "$TEST_DEV"`: marks the filesystem as a seeding device.
- `nextdevice()`: main test subroutine for devices 2..5.
- `run_mustfail ... dd ...`: asserts seed-only mount is not writable before sprout activation.
- `"$TOP/btrfs" device add ${loopdevs[$nextdev]} "$TEST_MNT"`: creates sprout relationship.
- `mount -o remount,rw`: explicit remount to writable mode for forward compatibility.
- `md5sum` / `md5sum2`: verifies content actually changes on rewrite and stays stable after remount.
- `filesystem label ... BTRFS-TESTS-SEED-$nextdev`: verifies filesystem metadata mutation in writable state.
- `run_check_umount_test_dev` sequencing: includes explicit unmount to avoid seed device mount conflicts noted for v6.17 behavior.

## Dependencies
- Test harness functions from `tests/common` (via `$TEST_TOP/common`), especially: `run_check*`, `run_mustfail`, mount/mkfs helpers, loop-device lifecycle helpers.
- Btrfs userland tools from build tree/system: `btrfs`, `btrfstune`, `mkfs.btrfs`, `btrfs-image`.
- Standard userland commands: `dd`, `md5sum`, `awk`, `yes`, `mkdir`, `mount`, `touch`, `rm`, `seq`.
- Root/sudo mediation via `$SUDO_HELPER`.

## Integration Role
- Belongs to `btrfs-progs/tests/misc-tests/046-seed-multi-mount` as a regression/integration test for seeding/sprout multi-mount behavior.
- Exercises interaction between filesystem state transitions (seed -> sprout), mount semantics, and device ownership constraints across kernel behavior changes.
- Uses multiple loop devices to emulate realistic device-add sprout workflows in CI.

## Risks and Edge Cases
- The function uses `file$nextdevice` in the must-fail write path (line 49), while the function parameter variable is `nextdev`; this appears to rely on empty/undefined expansion and may be a latent typo-risk.
- Read/write checks depend on dd/md5 behavior and may be sensitive to environment/tool differences.
- Kernel-specific holder behavior is acknowledged; future kernel changes can alter assumptions despite compensating unmount logic.
- Heavy coupling to harness globals (`TEST_DEV`, `TEST_MNT`) makes test flow order-sensitive.

## Study Notes
- The test intentionally proves three invariants per sprout cycle: seed mount is read-only, sprout becomes writable, and data/metadata remain consistent after remount and mount-by-new-device.
- `cond_wait_for_loopdevs` before remount indicates asynchronous loop-device availability can affect reliability.
- Cleanup is explicit (`cleanup_loopdevs`, `rm -rf mnt[0-9]`) to keep repeated test runs isolated.
