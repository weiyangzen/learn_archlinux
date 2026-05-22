# Research: `sources/base-system/btrfs-progs/tests/cli-tests/021-subvolume-multiple-arguments/test.sh`

## Purpose
This CLI test validates `btrfs subvolume create` behavior when multiple destination paths are passed in one command, including mixed validity cases and `-p` parent creation behavior.

## Important symbols and configuration
- `source "$TEST_TOP/common"`: imports the btrfs test harness helpers and environment.
- `setup_root_helper`, `prepare_test_dev`: initialize privilege helper and test block device.
- `run_check_mkfs_test_dev`, `run_check_mount_test_dev`: prepare and mount a clean filesystem for the test.
- `run_mustfail`: asserts a command fails (non-zero) while allowing postcondition checks.
- `run_check`: asserts command success.
- Key env vars:
- `$SUDO_HELPER`: privilege wrapper.
- `$TOP/btrfs`: tested btrfs binary.
- `$TEST_MNT`: mountpoint used for filesystem assertions.

## Dependencies
- Depends on the shared test harness in `tests/common` (resolved via `$TEST_TOP/common`).
- Depends on shell tools: `stat`, `find`, and mount/umount helpers from harness.
- Requires a runnable `btrfs` binary at `$TOP/btrfs`.

## Integration role in suite
- Belongs to `tests/cli-tests`, covering multi-argument subvolume create semantics.
- Specifically checks partial-success semantics:
- Without `-p`, one invalid target should make command fail, but valid targets should still be created.
- With `-p`, nested parent paths and path normalization (`./`, `..`, repeated `/`) should succeed.
- Ends with `run_check_umount_test_dev` for teardown consistency.

## Behavior and assertions
1. Creates three subvol paths in one command where one path is invalid (`non-exist-dir/subv0`) and two are valid (`subv1`, `subv2`); expects command failure and verifies valid ones exist.
2. Runs `subvolume create -p` with multiple paths and verifies parent directories/subvolumes are created for all specified destinations.
3. Tests canonicalization-tolerant path input with redundant separators and dot segments; verifies expected resulting directories/subvolume locations.
4. Lists tree via `find -ls` for diagnostic visibility.

## Risks and edge cases
- Assumes stable semantics that multi-target create can be partially successful while returning failure; behavior changes could break this test.
- Uses filesystem `stat` existence checks only; does not inspect subvolume metadata/details.
- Path normalization expectation (`dir3/dir1/./..//.///subv3//////` -> `dir3/subv3`) is implicit and could vary if parser/path handling changes.
- Relies on helper cleanup; failures before teardown might leave mounted state if harness does not trap globally.

## Study notes
- This test is useful when reviewing regressions around argument-loop execution and error aggregation in `subvolume create`.
- It documents that `-p` is expected to work across multiple destination arguments in one invocation, not only single-path usage.
