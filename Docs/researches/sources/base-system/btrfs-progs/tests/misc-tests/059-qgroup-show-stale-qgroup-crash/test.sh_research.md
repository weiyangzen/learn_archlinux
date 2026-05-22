# Research: sources/base-system/btrfs-progs/tests/misc-tests/059-qgroup-show-stale-qgroup-crash/test.sh

## Purpose
This shell test reproduces a quota-group edge case in Btrfs where stale qgroup metadata can exist after a sequence of subvolume create/delete operations. It validates that `btrfs qgroup show --sort path` completes without crashing while resolving path output.

## Important Symbols and Config
- `source "$TEST_TOP/common"`: Imports shared test harness helpers and environment.
- `setup_root_helper`, `prepare_test_dev`: Prepare privilege escalation and disposable block device.
- `run_check_mkfs_test_dev`, `run_check_mount_test_dev`, `run_check_umount_test_dev`: Standard lifecycle for isolated filesystem test setup/teardown.
- `count=24`: Number of subvolumes used to build mixed live/deleted qgroup state.
- `run_check ... dd if=/dev/zero ... count=1`: Seeds filesystem with a file write before quota operations.
- `btrfs quota enable "$TEST_MNT"`: Enables qgroup accounting.
- Loop logic:
  - Creates `subv1..subv24`.
  - Deletes even-numbered subvolumes immediately (`i % 2 == 0`) to create fragmented/stale path mapping conditions.
- Assertion point: `btrfs qgroup show --sort path "$TEST_MNT"` must succeed.

## Dependencies
- Bash runtime.
- Btrfs test harness (`$TEST_TOP/common`) and its helper functions (`run_check`, mount/mkfs wrappers, sudo helper wiring).
- Btrfs userspace binary at `$TOP/btrfs`.
- `dd`, loop/temporary block device support, and permissions required by harness.

## Integration Role
- Belongs to Btrfs `misc-tests` regression coverage.
- Guards CLI/reporting stability for qgroup path sorting, specifically after churn that may leave stale references.
- Integrates with broader harness result handling through `run_check`, so any non-zero command exit fails the test.

## Risks and Edge Cases
- Uses backtick command substitution (legacy style) in loop: functional, but less robust/readable than `$(...)`.
- Relies on environment-provided helpers; failures in harness setup can mask target behavior.
- Only checks for non-crash/command success; does not validate exact `qgroup show` output content.
- Fixed `count=24` may not stress all allocator or metadata corner cases across kernels/builds.

## Study Notes
- Regression intent is narrow: prevent a crash in path printing logic, not full qgroup correctness.
- The create/delete-even pattern is a compact way to produce live and removed subvolume history before querying sorted paths.
- Useful reference when investigating qgroup reporting failures that appear only with `--sort path`.
