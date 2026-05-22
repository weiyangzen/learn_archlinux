# Research: sources/base-system/btrfs-progs/tests/cli-tests/002-balance-full-no-filters/test.sh

## Purpose
This CLI test validates `btrfs balance` behavior for full-balance invocations without explicit filters. It checks that both explicit `--full-balance` and default `balance start` succeed, and that background full-balance emits the expected warning text.

## Important Symbols And Config
- `source "$TEST_TOP/common"`: imports the btrfs test harness helpers and shared environment.
- `check_prereq mkfs.btrfs`, `check_prereq btrfs`: gate execution on required tooling.
- `setup_root_helper`, `prepare_test_dev`: set up privilege wrapper and test block device.
- `run_check_mkfs_test_dev`, `run_check_mount_test_dev`: create and mount a fresh test filesystem.
- `run_check ... balance start --full-balance "$TEST_MNT"`: asserts explicit full balance can start.
- `run_check ... balance start "$TEST_MNT"`: asserts implicit no-filter balance start path works.
- `run_check_stdout ... balance start --background "$TEST_MNT" | grep -F "Full balance without filters requested."`: asserts warning output is present for background request.
- `run_mayfail ... balance cancel "$TEST_MNT"`: cleanup of possibly-running background balance.
- `run_check_umount_test_dev`: final unmount cleanup.

## Dependencies
- External commands: `mkfs.btrfs`, `btrfs`, `grep`, shell pipeline semantics.
- Test framework functions and variables from `common`: `run_check*`, `run_mayfail`, `_fail`, `$SUDO_HELPER`, `$TOP`, `$TEST_MNT`, `$TEST_TOP`.
- Requires root-capable execution path via helper.

## Integration Role
- Part of `btrfs-progs` CLI regression suite.
- Exercises UX/behavior contract around "full balance without filters" messaging and command compatibility.
- Provides coverage for both foreground and background invocation forms to catch behavior regressions in balance start paths.

## Risks And Edge Cases
- Output-string coupling: test depends on exact warning text; message wording changes will break test even if behavior is correct.
- Timing/state sensitivity: background balance may finish quickly, hence `balance cancel` is intentionally `mayfail`.
- Pipeline robustness note in script (`grep` not using `-q`) avoids SIGPIPE side effects and is important for reliable pass/fail semantics.

## Study Notes
- This script is intentionally minimal and focused on behavioral assertions rather than data movement validation.
- The most important assertion is warning visibility for `--background` full-balance without filters, which acts as a safety/awareness signal.
- Cleanup is explicit and resilient, matching common patterns in btrfs CLI tests.
