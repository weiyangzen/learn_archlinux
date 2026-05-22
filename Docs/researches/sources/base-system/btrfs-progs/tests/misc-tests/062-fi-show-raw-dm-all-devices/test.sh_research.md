# Research: sources/base-system/btrfs-progs/tests/misc-tests/062-fi-show-raw-dm-all-devices/test.sh

## Purpose
This test validates that `btrfs filesystem show` can correctly recognize and report a filesystem when the device is addressed through both the canonical `/dev/mapper/<name>` node and its raw resolved path (`readlink -f`), including with `--all-devices`.

## Important Symbols and Config
- `source "$TEST_TOP/common"`: imports the btrfs test harness utilities and shared environment.
- Prerequisite gates:
- `check_prereq mkfs.btrfs`
- `check_global_prereq udevadm`
- `check_dm_target_support linear`
- Privilege and device setup:
- `setup_root_helper`
- `prepare_test_dev`
- Collision-resistant DM name:
- `chars=( {0..9} {a..z} {A..Z} )`
- `rand=...` (4 random base62 chars)
- `dmname=btrfs-test-device-"$rand"`
- Backing device creation:
- `_mktemp_local img 2g`
- `losetup --find --show img` -> `loopdev`
- `dmsetup create "$dmname" --table "0 1048576 linear $loopdev 0"`
- Udev synchronization and visibility check:
- `udevadm settle`
- `if ! [ -b "$dmdev" ]; then _not_run ...; fi`
- Core assertions (command-level):
- `mkfs.btrfs -f "$dmdev"`
- `btrfs filesystem show`
- `btrfs filesystem show "$dmdev"`
- `btrfs filesystem show --all-devices "$dmdev"`
- `btrfs filesystem show "$dmraw"`
- `btrfs filesystem show --all-devices "$dmraw"`

## Dependencies
- External tools: `mkfs.btrfs`, `btrfs`, `dmsetup`, `losetup`, `udevadm`, `lsblk`, `truncate`, `readlink`.
- Kernel/userspace features: device-mapper linear target and udev-managed `/dev/mapper` nodes.
- Test framework functions from `common`: `run_check`, `run_check_stdout`, `run_mayfail`, `_mktemp_local`, `_not_run`, prereq helpers.

## Integration Role
- Located in `btrfs-progs/tests/misc-tests`, this script is a regression guard for device-path handling in `filesystem show`.
- It exercises a realistic stack (file -> loop device -> dm-linear mapper device -> Btrfs filesystem) to catch failures where raw mapper paths might not be recognized consistently.

## Risks and Edge Cases
- Timing sensitivity: relies on `udevadm settle`; slow or atypical udev behavior can still produce flakes.
- Random suffix reduces but does not eliminate naming collisions under extreme parallelism.
- Hardcoded DM table length (`1048576` sectors) assumes compatibility with the 2G loop-backed image and sector sizing expectations.
- Cleanup is mostly robust, but failed intermediary steps could leave transient DM/loop artifacts until harness teardown.

## Study Notes
- The primary behavior under test is path equivalence handling (`/dev/mapper/name` vs resolved raw node).
- `_not_run` is used for environment insufficiency (device not visible) rather than hard failure, which keeps CI signal focused on real regressions.
- Including both default and `--all-devices` invocations verifies that code paths for filtered and expanded device reporting both accept mapper-backed inputs.
