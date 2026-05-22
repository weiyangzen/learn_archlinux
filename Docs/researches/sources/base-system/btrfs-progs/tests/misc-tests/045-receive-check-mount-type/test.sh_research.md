# Research: sources/base-system/btrfs-progs/tests/misc-tests/045-receive-check-mount-type/test.sh

## Purpose
This shell test validates `btrfs receive` mount-point detection behavior. It ensures receive is rejected when the target path is actually on a non-Btrfs mount (tmpfs), while allowing receive on a sibling path that remains on the underlying Btrfs test mount. It specifically guards against a historic substring-based mount-root resolution bug.

## Important Symbols and Configuration
- `source "$TEST_TOP/common"`: imports shared test harness functions, environment variables, and wrappers.
- `check_prereq mkfs.btrfs` / `check_prereq btrfs`: hard prerequisites for test execution.
- `setup_root_helper`, `prepare_test_dev`: initialize privileged helper and loop/device-backed test filesystem.
- `run_check_mkfs_test_dev`, `run_check_mount_test_dev`: create and mount the Btrfs test device.
- `$TEST_MNT`: primary mounted test root where operations are performed.
- `$SUDO_HELPER`: privilege wrapper used for mount and Btrfs subcommands.
- `$TOP/btrfs`: tested btrfs-progs binary under test tree.
- `run_mustfail "no receive on tmpfs" ... receive -f send.data ./foo` and `./foo/bar`: core negative assertions.
- `run_check ... receive -f send.data ./foobar`: positive assertion for valid Btrfs target.

## Dependencies
- External tools: `mkfs.btrfs`, `mount` with `tmpfs`, and functional `btrfs` userspace commands (`subvolume`, `snapshot`, `send`, `receive`).
- Test harness: `common` helpers (`run_check`, `run_mustfail`, mount/unmount helpers) and environment variables (`TEST_TOP`, `TOP`, `TEST_MNT`, `SUDO_HELPER`).
- Runtime requirements: permission to mount filesystems and manage test block devices.

## Integration Role
- Located under misc tests, this script is a regression coverage node for receive-path safety and correctness.
- It integrates with the shared btrfs-progs test framework and contributes pass/fail signal to CI and local regression runs.
- It models mixed-mount path topology (`foo` mounted tmpfs; `foobar` on Btrfs) to verify mount-root lookup logic under ambiguous prefixes.

## Risks and Failure Modes
- Environment sensitivity: failures can stem from missing privileges/capabilities rather than product regressions.
- Mount cleanup fragility: if interruption occurs mid-test, leftover tmpfs or test mounts may affect later tests.
- Path assumption risk: correctness depends on deterministic relationship between `foo`, `foo/bar`, and `foobar` mount containment.
- Regression scope limit: test focuses on receive target-path mount typing and does not validate broader send/receive stream integrity.

## Study Notes
- The test builds minimal reproducible context: create subvolume -> readonly snapshot -> send stream file -> receive attempts.
- Negative checks intentionally use both mount root (`./foo`) and child path (`./foo/bar`) to confirm containment-based rejection, not only exact-path rejection.
- Final unmount sequence (`run_check_umount_test_dev "foo"`, then parent unmount) reflects expected teardown order for nested mounts.
