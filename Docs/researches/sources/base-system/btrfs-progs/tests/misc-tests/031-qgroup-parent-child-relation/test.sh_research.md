## Source File
`sources/base-system/btrfs-progs/tests/misc-tests/031-qgroup-parent-child-relation/test.sh`

## Purpose
Validates that `btrfs qgroup show` reports parent-child quota group relationships correctly after creating and assigning qgroups on a fresh test filesystem.

## Important Symbols And Config
- `source "$TEST_TOP/common"`: imports the shared btrfs-progs test harness functions and environment.
- `check_prereq mkfs.btrfs` and `check_prereq btrfs`: hard gates so the test only runs when required tools exist.
- `setup_root_helper`, `prepare_test_dev`, `run_check_mkfs_test_dev`, `run_check_mount_test_dev`: standard harness setup for privileged, disposable test FS execution.
- `quota enable`, `qgroup create 1/0`, `qgroup assign 0/5 1/0`, `quota rescan -w`: core state transitions needed before asserting hierarchy visibility.
- `qgroup show --sort=-qgroupid -p` with `grep -q "1/0"`: checks parent-oriented output includes expected parent group.
- `qgroup show --sort=qgroupid -c` with `grep -q "0/5"`: checks child-oriented output includes expected child group.
- `_fail "...check failed..."`: explicit failure path with actionable log hint.

## Dependencies
- External commands: `mkfs.btrfs`, `btrfs`, `grep`, shell runtime (`/bin/bash`).
- Test harness contract from `common`: `run_check*` wrappers, mount/device lifecycle helpers, privilege helper variables (`$SUDO_HELPER`, `$TOP`, `$TEST_MNT`, `$TEST_TOP`).
- Requires root-capable execution path via helper because quota operations and mount operations are privileged.

## Integration Role
This is a focused regression-style test in `btrfs-progs/tests/misc-tests`, integrated into the broader shell-based test suite. It contributes coverage for qgroup relationship reporting correctness, not quota accounting math. It depends on harness-managed setup/teardown rather than self-contained environment management.

## Risks And Edge Cases
- Assertion strength is string-presence based (`grep -q`), so formatting changes or incidental matching could cause false positives/negatives.
- The test assumes qgroup IDs `1/0` and `0/5` are valid/available in the initialized test state.
- If `quota rescan -w` timing/behavior changes, the test may become flaky or slower.
- No negative assertions (for unexpected parent/child links), so it validates presence only.

## Study Notes
- The test intentionally runs both parent view (`-p`) and child view (`-c`) to validate bidirectional visibility.
- Sorting flags differ between checks (`--sort=-qgroupid` vs `--sort=qgroupid`), likely to stabilize output ordering for grep context in historical implementations.
- Cleanup is explicit (`run_check_umount_test_dev`) and relies on harness for any additional teardown.
