# Research: sources/base-system/btrfs-progs/tests/misc-tests/027-subvol-list-deleted-toplevel/test.sh

## Purpose
This shell test ensures the Btrfs toplevel subvolume (`id 5`) is not shown as a normal subvolume and is not shown as a deleted subvolume.

## Important Symbols / Config
- `source "$TEST_TOP/common"`: imports the shared btrfs-progs test harness.
- `check_prereq mkfs.btrfs` and `check_prereq btrfs`: gate execution on required binaries.
- `setup_root_helper`: prepares privileged command execution through `$SUDO_HELPER`.
- `prepare_test_dev`, `run_check_mkfs_test_dev`, `run_check_mount_test_dev`, `run_check_umount_test_dev`: standardized test device lifecycle.
- `run_check_stdout ... btrfs subvolume list "$TEST_MNT" | grep -i -q "id 5" && _fail ...`: fails if toplevel appears in regular list.
- `run_check_stdout ... btrfs subvolume list -d "$TEST_MNT" | grep -i -q "id 5.*DELETED" && _fail ...`: fails if toplevel appears in deleted list.

## Dependencies
- External tools: `bash`, `mkfs.btrfs`, `btrfs`, `grep`.
- Internal test framework from `tests/common` via `$TEST_TOP/common`.
- Harness-provided variables: `TEST_TOP`, `TOP`, `TEST_MNT`, `SUDO_HELPER`.

## Integration Role
- Located in `tests/misc-tests`, functioning as a regression guard for `btrfs subvolume list` behavior.
- Verifies a core semantic boundary: special toplevel metadata must not be surfaced as regular/deleted subvolume entries.

## Risks
- Output-coupled matching: grep checks depend on textual format (`id`, `DELETED`) and may break on CLI output changes.
- Harness coupling: missing helper functions or environment setup causes pre-assertion failures.
- Negative-check only: validates absence of `id 5`, not broader correctness of other listed entries.

## Study Notes
- The test encodes a Btrfs invariant (`id 5` is special) using two explicit absence assertions.
- It is lightweight but high-signal for regressions that accidentally expose internal/toplevel bookkeeping as user-facing subvolumes.
