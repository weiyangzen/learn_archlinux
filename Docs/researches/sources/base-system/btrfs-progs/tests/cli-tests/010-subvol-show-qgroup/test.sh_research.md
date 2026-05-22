# Research: sources/base-system/btrfs-progs/tests/cli-tests/010-subvol-show-qgroup/test.sh

## Purpose
This CLI test validates `btrfs subvolume show` behavior around qgroup visibility and limits. It checks output paths for three states: quotas disabled, quotas enabled with an exclusive limit applied, and subvolumes without limits.

## Important Symbols and Config
- `source "$TEST_TOP/common"`: pulls in the btrfs-progs test harness functions and environment.
- `check_prereq mkfs.btrfs` / `check_prereq btrfs`: ensures required binaries exist before test execution.
- `setup_root_helper`, `prepare_test_dev`, `run_check_mkfs_test_dev`, `run_check_mount_test_dev`: initialize and mount an isolated test filesystem.
- `run_check`: wrapper enforcing successful command execution.
- `run_check_stdout`: captures command output; used here to get `rootid`.
- `SUDO_HELPER`, `TOP`, `TEST_MNT`: harness-provided execution and path variables.
- `rootid=$(... inspect rootid ...)`: discovers subvolume ID for qgroup targeting.

## Dependencies
- External tools: `mkfs.btrfs`, `btrfs`.
- Test harness: `$TEST_TOP/common` and its helpers (`run_check*`, setup/teardown helpers).
- Requires privilege escalation path via `$SUDO_HELPER` for filesystem operations.

## Integration Role
- Location: `tests/cli-tests/010-subvol-show-qgroup/` in `btrfs-progs` test suite.
- Role in suite: regression coverage for the interaction between `subvolume show`, quota enablement, and qgroup limits.
- Workflow exercised:
1. Create `subv2` before quota enablement and show it.
2. Enable quota.
3. Create `subv1`, derive its root ID, set qgroup exclusive limit (`1G`) on `0/<rootid>`.
4. Run `qgroup show` and `subvolume show` on mount root, `subv1`, and `subv2`.
5. Unmount test device.

## Risks and Edge Cases
- Assertions are implicit: success/failure depends on command exit status; no explicit output matching in this script, so subtle format regressions may pass if exit codes remain zero.
- `qgroup limit -e 1G` assumes consistent qgroup semantics and unit parsing across versions.
- Relies on harness stability for root privilege execution and cleanup.

## Study Notes
- Test intent is scenario-based rather than strict golden-output verification.
- The key behavior under test is differential qgroup reporting:
- `subv1` should reflect exclusive limit context after quota setup.
- `subv2` (created before quota enable) should show no limit association.
- Mount root `subvolume show` is checked as a baseline with no explicit limit.
