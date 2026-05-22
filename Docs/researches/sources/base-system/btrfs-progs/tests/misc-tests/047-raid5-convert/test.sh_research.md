# Research: sources/base-system/btrfs-progs/tests/misc-tests/047-raid5-convert/test.sh

## Purpose
This test validates warning behavior during Btrfs metadata profile conversion with `btrfs balance start`. It specifically checks that converting metadata to `raid5` emits a warning, while conversions to other profiles like `raid1c3`/`raid1c4` do not.

## Important Symbols / Config
- `source "$TEST_TOP/common"`: pulls in the shared btrfs-progs test harness and helper functions.
- `check_prereq mkfs.btrfs` and `check_prereq btrfs`: hard prerequisites for test execution.
- `setup_loopdevs 6` and `prepare_loopdevs`: provisions six loop devices to emulate a multi-device filesystem.
- `TEST_DEV=${loopdevs[1]}`: chooses a mount target device from prepared loop devices.
- `mkfs.btrfs -f -d single -m single "${loopdevs[@]}"`: creates a filesystem with data/metadata in `single` profile before conversions.
- `balance start -mconvert=...`: core operation under test.
- `run_check_stdout ... | grep -q WARNING`: captures and inspects command output for warning presence/absence.
- `run_mayfail ... raid0` followed by forced `-f`: verifies normal conversion semantics around non-warning profiles and force behavior.

## Dependencies
- External commands/binaries:
  - `mkfs.btrfs`
  - `btrfs`
  - `grep`
  - `bash`
- Test framework functions from `common`:
  - `run_check`, `run_check_stdout`, `run_mayfail`, `_fail`
  - `setup_root_helper`, `setup_loopdevs`, `prepare_loopdevs`, `run_check_mount_test_dev`, `run_check_umount_test_dev`, `cleanup_loopdevs`
- Environment variables from harness:
  - `TEST_TOP`, `TOP`, `SUDO_HELPER`, `TEST_MNT`, `loopdevs`

## Integration Role
This file is a targeted regression/behavior test in `tests/misc-tests`, ensuring CLI UX/safety messaging for RAID56 profile conversions remains correct. It protects against:
- missing warning for risky RAID56 metadata conversion (`raid5` expected warning), and
- warning leakage into unrelated conversion profiles (`raid1c3`, `raid1c4` expected no warning).

## Risks / Fragility
- Output matching is coarse (`grep -q WARNING`); any wording/casing changes in warning text could cause false negatives/positives.
- The `raid6` path is executed with `-f` but warning content is not explicitly asserted, so only partial coverage for RAID56 warning policy.
- Relies on loop devices and privileged operations; environment setup issues can fail test independent of logic.
- `run_mayfail` for `raid0` assumes known preconditions in balance conversion rules; behavior changes in btrfs-progs may require test updates.

## Study Notes
- The script mixes strict pass/fail assertions (`run_check`) with expected-failure tolerance (`run_mayfail`) to model command-policy boundaries.
- It intentionally initializes with `-m single` then exercises metadata profile conversion only (`-mconvert=...`), isolating metadata warning logic from data profile concerns.
- Cleanup is explicit (`run_check_umount_test_dev`, `cleanup_loopdevs`), aligning with suite conventions for reusable loop device test environments.
