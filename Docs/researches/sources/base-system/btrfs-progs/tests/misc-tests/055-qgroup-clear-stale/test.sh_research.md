# Research: sources/base-system/btrfs-progs/tests/misc-tests/055-qgroup-clear-stale/test.sh

## Purpose
This test validates that `btrfs qgroup clear-stale` removes stale quota group entries after a subvolume has been deleted and fully cleaned up.

## Important Symbols and Configuration
- `source "$TEST_TOP/common"`: imports the btrfs test harness helpers and shared environment.
- `check_prereq mkfs.btrfs` and `check_prereq btrfs`: hard prerequisites for filesystem creation and CLI operations.
- Harness/setup helpers:
- `setup_root_helper`
- `prepare_test_dev`
- `run_check_mkfs_test_dev`
- `run_check_mount_test_dev`
- Core variables from harness context:
- `$TOP/btrfs`: btrfs CLI binary path under test.
- `$TEST_MNT`: mounted test filesystem path.
- `$SUDO_HELPER`: privilege escalation wrapper for operations requiring root.
- `rootid=$(run_check_stdout "$TOP/btrfs" inspect-internal rootid "$TEST_MNT/subv1")`: captures subvolume root id for later stale-qgroup detection.

## Execution Flow
1. Format and mount test device via harness helpers.
2. Enable quota (`quota enable`) and create subvolume `subv1`.
3. Read qgroup state, capture `subv1` root id, then delete `subv1`.
4. Wait for async deletion completion with `subvolume sync "$TEST_MNT" "$rootid"`.
5. Run `qgroup clear-stale` once deletion cleanup is complete.
6. Verify output of `qgroup show` does not contain `0/$rootid` and does not contain `<stale>`.
7. Unmount test device.

## Dependencies
- External tools: `mkfs.btrfs`, `btrfs`, `grep`, Bash shell.
- Test framework glue from `tests/common` (via `$TEST_TOP/common`).
- Requires root-capable execution path (`$SUDO_HELPER`) for most btrfs operations.

## Integration Role
This file is a targeted regression/behavior test in `misc-tests`, ensuring qgroup accounting cleanup works correctly around delayed subvolume deletion. It guards against lingering stale qgroup records that would otherwise pollute quota reporting.

## Risks and Edge Cases
- Asynchronous deletion timing is critical; without `subvolume sync`, the test could produce false outcomes.
- Output-format coupling: stale detection relies on string matching (`0/$rootid`, `<stale>`), so CLI output changes could break assertions.
- Environment sensitivity: any failure in test harness setup, privilege helper, or quota enablement causes early abort through `run_check`.

## Study Notes
- The explicit `subvolume sync` call is the key semantic step: `clear-stale` is expected to succeed only after deletion is fully realized.
- Assertions intentionally check both specific qgroup id and generic stale marker to catch multiple stale-reporting modes.
