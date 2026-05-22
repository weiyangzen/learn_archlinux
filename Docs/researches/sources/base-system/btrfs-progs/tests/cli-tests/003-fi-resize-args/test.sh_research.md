# Research: sources/base-system/btrfs-progs/tests/cli-tests/003-fi-resize-args/test.sh

## Purpose
This CLI test validates argument parsing and basic behavior of `btrfs filesystem resize`, including required argument count handling, accepted resize syntax variants, optional `--` separator behavior, and a specific error path when a device/image file is passed instead of a mounted directory.

## Important Symbols / Config
- `source "$TEST_TOP/common"`: imports shared test harness functions and environment.
- `check_prereq mkfs.btrfs` / `check_prereq btrfs`: enforces required tooling.
- `setup_root_helper`, `prepare_test_dev 2g`, `run_check_mkfs_test_dev`, `run_check_mount_test_dev`: fixture setup for a mounted Btrfs test filesystem.
- `for sep in '' '--'`: executes each test case with and without explicit end-of-options separator.
- `run_check_stdout ... | grep -q ... || _fail ...`: asserts exact CLI error text for missing arguments (`0` and `1` given).
- `run_check $SUDO_HELPER ...`: validates accepted resize forms execute successfully.
- Accepted resize forms covered: `-128M`, `+128M`, `512M`, `max`, and devid-prefixed forms `1:-128M`, `1:512M`, `1:+128M`, `1:max`.
- `run_mustfail_stdout ... "$TEST_DEV"`: verifies file/image misuse path and expected guidance: use `--offline`.
- `run_check_umount_test_dev`: teardown.

## Dependencies
- Test harness from `tests/cli-tests/common` (via `$TEST_TOP/common`) for all helper functions and logging/failure behavior.
- Built `btrfs` CLI expected at `$TOP/btrfs`.
- Root/sudo execution support through `$SUDO_HELPER` for operations requiring elevated privileges.
- Linux environment with loop/device-backed test storage usable by `prepare_test_dev`.

## Integration Role
- Belongs to `btrfs-progs` CLI regression tests, specifically argument-parsing coverage for `filesystem resize`.
- Guards user-facing diagnostics by matching exact message strings for argument-count failures.
- Confirms parser compatibility for both direct and `--`-separated invocation styles, reducing shell/option parsing regressions.
- Adds negative-path UX coverage for wrong target type (file image vs mount point).

## Risks and Fragility
- Exact-string `grep` assertions are brittle if upstream wording changes while behavior remains correct.
- Hardcoded device id `1:` assumes fixture layout remains stable; nonstandard setups could invalidate semantics.
- Size deltas and `max` operations depend on fixture capacity assumptions from `prepare_test_dev 2g`.
- Reliance on sudo/root helper and mount operations can fail in constrained CI/sandbox environments.

## Study Notes
- The test is parser- and message-centric, not deep semantic validation of post-resize filesystem state.
- Running each case with `''` and `'--'` is a deliberate compatibility check around option termination handling.
- The image-file negative test indicates `btrfs filesystem resize` has online/offline mode distinctions and enforces path-type expectations.
