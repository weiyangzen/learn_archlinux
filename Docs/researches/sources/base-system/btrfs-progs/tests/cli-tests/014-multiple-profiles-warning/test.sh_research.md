# Research: sources/base-system/btrfs-progs/tests/cli-tests/014-multiple-profiles-warning/test.sh

## Purpose
This CLI test verifies that `btrfs` commands emit the warning text `Multiple block group profiles detected` when a filesystem contains mixed block-group profiles (eg, some chunks remain `single` while others are converted to `raid1`). It validates behavior for both separate data/metadata mode and `--mixed` mode.

## Important Symbols And Config
- `source "$TEST_TOP/common"`: imports the btrfs test harness helpers and shared environment.
- `check_prereq mkfs.btrfs` / `check_prereq btrfs`: hard prerequisites.
- `setup_root_helper`, `setup_loopdevs 4`, `prepare_loopdevs`: prepares privileged execution and four loop devices.
- `TEST_DEV=${loopdevs[1]}`: mount target device chosen from prepared loop devices.
- `msg="Multiple block group profiles detected"`: exact expected warning substring.
- `test_run_commands()`: central assertion function; checks warning appearance for:
  - `btrfs filesystem df`
  - `btrfs device delete`
  - `btrfs device add -f`
  - `btrfs device usage`
  - `btrfs balance pause` (may fail, but output must include warning)
  - `btrfs balance cancel` (same pattern)
- Data generation via `dd ... bs=100M count=1` loops to force chunk allocation before partial profile conversion.
- Partial conversion operations creating multi-profile state:
  - non-mixed: `balance start -dconvert=raid1,limit=1`
  - mixed: `balance start -mconvert=raid1,usage=50 -dconvert=raid1,usage=50`

## Dependencies
- External binaries: `mkfs.btrfs`, `btrfs`, `dd`, `grep`, shell coreutils.
- Test harness functions from `common`: `run_check`, `run_check_stdout`, `run_mayfail_stdout`, `_fail`, `_log`, mount/unmount helpers, and loopdev lifecycle helpers.
- Requires root-capable helper via `$SUDO_HELPER` for mkfs, balance, device add/delete, and file-writing operations.

## Integration Role
- Belongs to btrfs-progs CLI test suite (`tests/cli-tests`), acting as a regression test for warning/reporting paths rather than for data integrity.
- Exercises warning consistency across command families: filesystem report commands, device management commands, and balance control commands.
- Uses two filesystem layouts (separate metadata/data and mixed block-group mode) to ensure warning logic is not layout-specific.

## Risks / Fragility
- Relies on exact warning text; minor wording changes can fail the test even if behavior is semantically correct.
- Heuristic data fill (`dd` loop counts, `usage=50`, `limit=1`) assumes predictable chunk allocation; environment differences can affect whether multiple profiles are actually created.
- Uses mutable loop device set including delete/add of `loopdevs[4]`; external interference with loop devices can destabilize runs.
- `balance pause/cancel` checks output even when command may fail, so unexpected stderr/stdout formatting changes can break assertions.

## Study Notes
- The script intentionally creates *partial* conversion states to trigger “multiple profiles” warnings; it is not testing successful full conversion.
- `run_check_stdout ... | grep -q "$msg"` is the dominant assertion pattern for user-visible warnings.
- For mixed mode, `limit=1` is documented as ineffective here; the test switches to `usage` filters to achieve partial conversion.
- Cleanup path is explicit (`run_check_umount_test_dev`, `cleanup_loopdevs`), indicating this test expects disposable block devices and mount state isolation.
