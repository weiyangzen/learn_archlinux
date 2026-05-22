# Research: sources/base-system/btrfs-progs/tests/misc-tests/035-receive-common-mount-point-prefix/test.sh

## Purpose
This shell test validates a historical `btrfs receive` mount-point detection bug: when the destination path shares a prefix with an actual mount point (for example `ddis` and `ddis-not-a-mount`), receive must resolve the correct mount root and succeed.

## Important Symbols and Config
- `source "$TEST_TOP/common"`: imports the btrfs-progs test harness helpers and environment.
- `_not_run "fix not available"`: hard-disables execution because the related upstream fix was reverted in v4.20.2.
- `check_prereq btrfs` and `check_prereq mkfs.btrfs`: enforces required binaries before test logic.
- `setup_root_helper` and `$SUDO_HELPER`: prepares privileged execution path for loop/mount operations.
- `_mktemp_local dev1 1G`, `_mktemp_local dev2 1G`: creates backing files for two loop devices.
- `run_check` / `run_check_stdout`: wrapper assertions from the test harness; failures abort test.
- `$TEST_MNT`, `$TOP/mkfs.btrfs`, `$TOP/btrfs`: harness-provided mount root and binary locations.

## Dependencies
- Linux loop-device support (`losetup`) and mount/umount capability.
- `btrfs-progs` executables (`mkfs.btrfs`, `btrfs send`, `btrfs receive`, subvolume snapshot).
- Test framework functions from `tests/common` (`_mktemp_local`, `cond_wait_for_loopdevs`, `run_check`, etc.).

## Integration Role
- Lives in `tests/misc-tests` as a regression guard for path-prefix mount resolution.
- Exercises a realistic send/receive flow using two filesystems:
  - `loop1` mounted at `$TEST_MNT`
  - `loop2` mounted at `$TEST_MNT/ddis`
  - receive target at `$TEST_MNT/ddis-not-a-mount`
- Confirms destination mount detection should choose `$TEST_MNT` rather than `$TEST_MNT/ddis`.

## Risks and Caveats
- Currently non-executing (`_not_run`), so it documents intent but does not protect against regressions in CI.
- Requires root-like operations and kernel features; fragile in constrained/containerized runners.
- Cleanup relies on sequential success; abrupt termination could leave loop devices/mounts behind.

## Study Notes
- Core regression condition is a **partial-prefix collision** in mount-point matching.
- The test models this explicitly with sibling paths (`ddis` mount vs `ddis-not-a-mount` destination).
- If re-enabled later, this test should be paired with checks for robust cleanup on failure paths.
