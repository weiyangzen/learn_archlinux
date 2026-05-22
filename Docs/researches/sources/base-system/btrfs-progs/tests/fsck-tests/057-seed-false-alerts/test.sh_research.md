# Research: sources/base-system/btrfs-progs/tests/fsck-tests/057-seed-false-alerts/test.sh

## Purpose
This test verifies that `btrfs check` does not emit a known false warning (`fix-device-size`) on both a **seed** filesystem and the resulting **sprouted** filesystem after adding a second device.

## Important symbols and configuration
- `source "$TEST_TOP/common"`: pulls in the btrfs-progs test harness functions/vars.
- Prereq gates:
  - `check_prereq btrfs`
  - `check_prereq mkfs.btrfs`
  - `check_prereq btrfstune`
  - `check_global_prereq losetup`
- Privileged setup:
  - `setup_root_helper`
  - `setup_loopdevs 2`, `prepare_loopdevs`
- Device mapping:
  - `dev1=${loopdevs[1]}` (seed device)
  - `dev2=${loopdevs[2]}` (added/sprouted device)
  - `TEST_DEV=$dev1`
- Seed/sprout creation flow:
  - `mkfs.btrfs -f "$dev1"`
  - `btrfstune -S 1 "$dev1"` (mark filesystem as seed)
  - mount via `run_check_mount_test_dev`
  - `btrfs device add -f "$dev2" "$TEST_MNT"`
  - manual `umount "$TEST_MNT"`
- Output capture and assertion:
  - temp files via `_mktemp ...`
  - `run_check_stdout ... btrfs check "$dev1"` and `... "$dev2"`
  - `grep -q "fix-device-size"` must be false for both outputs

## Dependencies
- External tools: `btrfs`, `mkfs.btrfs`, `btrfstune`, `losetup`, `umount`, `grep`, `rm`.
- Harness helpers from `common`: `run_check`, `run_check_stdout`, `_mktemp`, `_fail`, cleanup/mount helpers, and environment variables like `TOP`, `TEST_MNT`, `SUDO_HELPER`.

## Integration role in test suite
- Lives under `tests/fsck-tests`, so it is a regression/behavior guard for offline check behavior.
- Specifically protects against false-positive warnings in seeded/sprouted multi-device workflows.
- Uses standard harness conventions (prereq checks, root helper, loop devices), making it compatible with batch execution in btrfs-progs test infrastructure.

## Risks and edge cases
- Cleanup on failure is duplicated manually before `_fail`; if future edits add new temp artifacts, leak risk rises.
- Comment notes umount helper is unsuitable for this case; changing helper behavior could break this test silently if reverted.
- Assertion is string-based (`fix-device-size`), so message text changes in `btrfs check` could cause brittle failures or missed regressions.

## Study notes
- Core scenario: seed FS (`-S 1`) + device add creates sprouted state; both should be check-clean with respect to size-fix warning.
- This script is intentionally warning-focused, not full fsck correctness coverage.
- Good companion reading would be nearby fsck seed/sprout regression tests to understand expected warning taxonomy.
