# Research: sources/base-system/btrfs-progs/tests/misc-tests/010-convert-delete-ext2-subvol/test.sh

## Purpose
This test validates a rollback safety edge case for `btrfs-convert`: after converting an ext4 filesystem to Btrfs, if the preserved pre-conversion subvolume (`ext2_saved`) is deleted (with cleanup), rollback should fail and report that the saved original filesystem metadata is missing/deleted.

## Important Symbols and Config
- `source "$TEST_TOP/common"`: imports shared test harness functions, variables, and failure handling.
- `check_prereq btrfs-convert` and `check_prereq btrfs`: gate execution on required tools.
- `setup_root_helper`, `prepare_test_dev`: initialize privileged execution and test block device.
- `TEST_DEV`, `TEST_MNT`, `TOP`, `SUDO_HELPER`: harness-provided runtime paths and privilege wrapper.
- `run_check ...`: executes commands and fails test on non-zero exit.
- `run_check_stdout "$TOP/btrfs-convert" --rollback "$TEST_DEV" | grep -q 'is it deleted'`: asserts rollback emits expected failure text.
- `btrfs subvolume delete -c "$TEST_MNT/ext2_saved"`: deletes rollback-critical preserved subvolume and commits cleanup.

## Dependencies
- External binaries: `truncate`, `mkfs.ext4`, `btrfs-convert`, `btrfs`, `grep`.
- Privileged environment to create/format/mount block-backed test device.
- Shared btrfs-progs test framework (`$TEST_TOP/common`) for orchestration helpers.

## Integration Role
- Located in `tests/misc-tests`, this script covers a negative rollback path that complements normal successful conversion/rollback tests.
- Uses `inspect-internal dump-tree` before and after deletion to ensure on-disk tree state is exercised around rollback behavior.
- Protects against regressions where rollback might incorrectly proceed after partial/complete removal of conversion backup structures.

## Risks and Edge Cases
- Assertion is string-fragile: it depends on rollback output containing `is it deleted`; message text changes can break the test without semantic regression.
- Test relies on destructive filesystem operations; environmental flakiness (loop devices, mount permissions, kernel behavior) can cause non-deterministic failures.
- Uses ext4 creation while backup subvolume name is `ext2_saved` (historical naming in btrfs-convert), which can confuse new maintainers.

## Study Notes
- Flow summary: create 2G device -> format ext4 -> convert to Btrfs -> mount -> delete `ext2_saved` -> unmount -> run rollback and require failure message.
- `-c` on subvolume delete is significant: it enforces cleanup/commit semantics relevant to making rollback metadata unavailable.
- This script is concise (758-byte ASCII Bash) and serves as a targeted regression guard for rollback integrity checks.
