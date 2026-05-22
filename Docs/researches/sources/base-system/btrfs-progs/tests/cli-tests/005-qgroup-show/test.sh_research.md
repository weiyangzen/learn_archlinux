# Research: sources/base-system/btrfs-progs/tests/cli-tests/005-qgroup-show/test.sh

## Purpose
This CLI test validates `btrfs qgroup show` behavior across quota states and privilege contexts. It specifically checks expected failure paths when quotas are disabled and success paths when quotas are enabled and queried with sufficient privileges.

## Important symbols and config
- `source "$TEST_TOP/common"`: imports shared test harness helpers and environment variables.
- `check_prereq mkfs.btrfs`, `check_prereq btrfs`: gate test execution on required tools.
- `setup_root_helper`, `prepare_test_dev`: initialize elevated execution helper and scratch block device.
- `run_check_*` helpers: assert command success.
- `run_mayfail`: execute commands expected to potentially fail without failing the test harness.
- Key environment variables from harness:
  - `TOP`: path to built `btrfs` binary.
  - `TEST_MNT`: test mountpoint.
  - `SUDO_HELPER`: configured privilege escalation wrapper.

## Dependencies
- External binaries: `mkfs.btrfs`, `btrfs`.
- Shared harness file: `common` under test framework root.
- Kernel/filesystem support for Btrfs qgroups and quota operations.

## Integration role in test suite
- Belongs to `tests/cli-tests/005-qgroup-show`, focused on qgroup CLI semantics.
- Exercises both text and JSON output modes (`--format json`) for parity.
- Verifies non-root behavior differs from root behavior after `quota enable` and `qgroup limit`.
- Provides regression coverage for permission/state-dependent qgroup listing behavior.

## Behavioral flow
1. Prepare and mount test device.
2. With quotas disabled, run `qgroup show` (plain + JSON) as user and via sudo helper, both marked `mayfail`.
3. Enable quota and set a qgroup limit (`128m`).
4. Re-run `qgroup show` as unprivileged user (`mayfail`) and as privileged user (`run_check` success expected), in both output formats.
5. Disable quota and unmount.

## Risks and edge cases
- Privilege assumptions: outcomes depend on exact `SUDO_HELPER` behavior and test runner permissions.
- State sensitivity: failures can be caused by environment setup/mount issues rather than qgroup logic.
- Output mode coupling: test checks command exit behavior, not deep validation of JSON schema/content.
- Platform variance: kernel or btrfs-progs version differences can alter permission/error semantics.

## Study notes
- `run_mayfail` vs `run_check` encodes expected contract directly; reading those transitions reveals intent.
- The explicit `quota enable`/`quota disable` pair ensures test isolation for subsequent cases.
- This case is primarily an exit-status and access-control test, not a formatting-content test.
