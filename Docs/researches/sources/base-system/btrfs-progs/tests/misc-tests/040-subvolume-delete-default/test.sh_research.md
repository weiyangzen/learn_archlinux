# Research: sources/base-system/btrfs-progs/tests/misc-tests/040-subvolume-delete-default/test.sh

## Purpose
This test verifies that `btrfs subvolume delete` refuses deletion of the currently configured default subvolume, both when addressed by path and by explicit subvolume ID.

## Important Symbols and Configuration
- `source "$TEST_TOP/common"`: pulls in the btrfs-progs test harness (helpers, env, assertions).
- `check_prereq mkfs.btrfs` and `check_prereq btrfs`: enforces required binaries.
- `setup_root_helper`, `prepare_test_dev`: provision privileged execution and a disposable test block device.
- `run_check_mkfs_test_dev`, `run_check_mount_test_dev`: format and mount the test filesystem.
- `$TOP/btrfs`: uses the in-tree `btrfs` binary under test, not necessarily host-installed binary.
- `for i in \`seq 10\`` with `subvolume create`: creates `subv1`..`subv10`.
- `inspect-internal rootid "$TEST_MNT/subv5"`: fetches subvolume ID used for default selection and later delete-by-id negative test.
- `subvolume set-default "$rootid" "$TEST_MNT"`: makes `subv5` the filesystem default subvolume.
- `run_mustfail ... subvolume delete "$TEST_MNT/"subv*`: expects command failure even though non-default subvolumes may be deleted.
- `run_mustfail ... subvolume delete --subvolid "$rootid" "$TEST_MNT"`: expects failure when directly targeting default by ID.
- `run_check_umount_test_dev`: cleanup/unmount.

## Dependencies
- External tools: `mkfs.btrfs`, `btrfs`, shell utilities (`seq`).
- Test framework contract from `common`: `run_check`, `run_check_stdout`, `run_mustfail`, device/mount lifecycle helpers, sudo handling (`$SUDO_HELPER`).
- Linux kernel + btrfs support required by test environment.

## Integration Role
- Located in `tests/misc-tests`, this is a negative-behavior regression test for subvolume safety rules.
- It validates command behavior at CLI layer and implicitly the kernel/ioctl-level default-subvolume protections exposed by the `btrfs` tool.
- Contributes to preventing regressions where default subvolume could be deleted, which could break mount semantics or system state assumptions.

## Risks and Edge Cases
- Glob delete (`subv*`) is intentionally broad and may partially succeed on non-default subvolumes; test only asserts global command failure, not per-subvolume post-state.
- The script captures `default` twice but does not assert values, so changed output format or unexpected default transitions may go unnoticed.
- Uses backtick command substitution (legacy style); functionally fine but less robust/readable than `$(...)`.
- Assumes deterministic creation and rootid retrieval for `subv5`; harness/environment issues could fail earlier than target assertions.

## Study Notes
- Core expected behavior: deletion attempts against current default subvolume must fail regardless of addressing mode (path or `--subvolid`).
- The comment clarifies accepted semantics for multi-target delete: operation may continue after individual failures and still return non-zero.
- For deeper tracing, review `common` helper definitions and btrfs-progs delete command exit-code policy in related tests.
