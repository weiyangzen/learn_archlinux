# Research: sources/base-system/btrfs-progs/tests/misc-tests/011-delete-missing-device/test.sh

## Purpose
This test validates `btrfs device delete missing` behavior in a degraded multi-device filesystem. It verifies two paths:
- Positive path: deleting a physically missing device placeholder succeeds and is persisted.
- Negative path: trying to remove `missing` when no device is missing fails with the expected error text.

## Important Symbols and Config
- `source "$TEST_TOP/common"`: imports the btrfs-progs test harness (helpers, env, assertion utilities).
- `check_prereq mkfs.btrfs` / `check_prereq btrfs`: gates execution on required binaries.
- `setup_root_helper`: configures privileged execution wrapper (`$SUDO_HELPER`).
- `setup_loopdevs 4` + `prepare_loopdevs`: creates 4 loop devices for multi-device RAID setup.
- `dev1=${loopdevs[1]}`: chosen as primary mount/check device.
- `devtodel=${loopdevs[3]}`: device intentionally wiped/detached to simulate missing member.
- `TEST_DEV=$dev1`: tells harness which device path backs mount helper flows.

Key test functions:
- `test_do_mkfs -m raid1 -d raid1`: creates filesystem and sanity-checks metadata with `dump-super`, `check`, and `filesystem show`.
- `test_wipefs`: wipes signatures on `devtodel`, detaches loop device, unsets `loopdevs[3]`, and confirms device visibility state.
- `test_delete_missing`: mounts degraded, executes `btrfs device delete missing`, remounts normal, and confirms neither raw device path nor `missing` token remains.
- `test_missing_error`: creates single-device fs and asserts `device remove missing` fails with `no missing devices found to remove`.

## Dependencies
- Local test harness from `tests/common` (via `$TEST_TOP/common`) for:
  - `run_check`, `run_check_stdout`, `run_mustfail_stdout`
  - `run_check_mount_test_dev`, `run_check_umount_test_dev`, `run_check_mkfs_test_dev`
  - `_fail`, loop-device lifecycle helpers
- System/userland tools: `mkfs.btrfs`, `btrfs`, `wipefs`, `losetup`, mount/umount operations.
- Privilege mechanism: `$SUDO_HELPER` wrapper used for commands requiring root.

## Integration Role
This script is part of `btrfs-progs` misc tests and acts as regression coverage for CLI/device-management semantics around missing devices. It binds storage setup, fault simulation (device disappearance), btrfs ioctl path (`device delete/remove missing`), and user-facing error contract into one deterministic flow.

## Risks and Fragility
- Error-string coupling: checks exact substring `no missing devices found to remove`; message changes can break test despite correct behavior.
- Environment sensitivity: loop-device availability, permissions, and kernel btrfs behavior can affect reliability.
- Index coupling: assumes `loopdevs[3]` is safe to detach and distinct from active primary path.
- Degraded mount prerequisite: requires kernel/filesystem state to allow degraded mount for the simulated layout.

## Study Notes
- `device delete` and `device remove` are both exercised; this implicitly verifies command alias/compat behavior for `missing` handling.
- Persistence validation is strong: test unmounts and remounts after delete before asserting final device list.
- The explicit `unset loopdevs[3]` keeps harness state aligned with forced `losetup -d`, preventing stale references in later checks.
