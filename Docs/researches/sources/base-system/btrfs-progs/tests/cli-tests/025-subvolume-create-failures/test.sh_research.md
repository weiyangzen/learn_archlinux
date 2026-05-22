# Research: sources/base-system/btrfs-progs/tests/cli-tests/025-subvolume-create-failures/test.sh

## Purpose
This CLI test validates failure semantics of `btrfs subvolume create` when target paths already exist, and confirms partial success behavior when multiple targets are passed in one invocation.

## Important Symbols / Config
- `source "$TEST_TOP/common"`: imports the btrfs test harness helpers and shared environment.
- `setup_root_helper`, `prepare_test_dev`: initialize privilege escalation and test block device context.
- `run_check_mkfs_test_dev`, `run_check_mount_test_dev`: format and mount a fresh test filesystem.
- `run_check`: executes commands expected to succeed.
- `run_mustfail "..." <cmd>`: executes commands expected to fail and enforces non-zero return behavior.
- Key environment variables from harness:
- `TEST_TOP`: root of test framework files.
- `TOP`: repository/build root used to locate the local `btrfs` binary.
- `TEST_MNT`: mountpoint for test filesystem.
- `SUDO_HELPER`: wrapper for root-required operations.

## Behavioral Flow
1. Create `subv1` as an existing subvolume and `subv2` as an existing regular file.
2. Verify `btrfs subvolume create` fails when target is existing subvolume (`subv1`).
3. Verify it also fails when target is existing non-directory file (`subv2`).
4. Run a multi-argument create over `subv1`, `subv2`, `subv3`; command must fail overall.
5. Confirm `subv3` was still created, proving mixed-result invocation can return failure while creating valid trailing targets.
6. Unmount test device.

## Dependencies
- Internal test harness in `tests/common` (via `$TEST_TOP/common`).
- Built `btrfs` CLI binary at `$TOP/btrfs`.
- System tools: `touch`, `stat`, mount/mkfs support exercised through harness helpers.
- Privilege path provided by `SUDO_HELPER`.

## Integration Role
- Located in btrfs-progs CLI regression tests (`tests/cli-tests`).
- Guards command return-code and side-effect contracts that scripts/automation may rely on:
- Existing paths must cause create failure.
- Batch create can be non-atomic across arguments.
- Complements parser/argument tests by asserting runtime filesystem-state edge behavior.

## Risks / Fragility
- Relies on harness correctness; if `run_mustfail` semantics change, this test may produce false confidence.
- Assumes deterministic behavior for multi-path create ordering and continuation after failures.
- No explicit assertion on error text; only return codes and filesystem side effects are validated.
- Environment-sensitive if mount/device setup in harness becomes flaky.

## Study Notes
- This test documents an important non-atomic behavior: overall failure does not imply rollback of successful path creations in the same command.
- For future hardening, adding checks for stderr patterns could better lock expected diagnostics.
