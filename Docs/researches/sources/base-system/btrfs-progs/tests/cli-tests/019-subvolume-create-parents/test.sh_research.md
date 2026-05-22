# Research: `sources/base-system/btrfs-progs/tests/cli-tests/019-subvolume-create-parents/test.sh`

## Purpose
This CLI test validates `btrfs subvolume create -p` behavior, especially automatic parent directory creation, path normalization handling, and expected failure when parent paths are missing without `-p`.

## Important Symbols / Config
- `source "$TEST_TOP/common"`: imports shared test harness helpers and environment.
- `setup_root_helper`, `prepare_test_dev`: initialize privileged test flow and test block device.
- `run_check_mkfs_test_dev`, `run_check_mount_test_dev`, `run_check_umount_test_dev`: lifecycle for creating/mounting/unmounting the temporary Btrfs filesystem.
- `run_check`: command wrapper asserting success.
- `run_mustfail "..." ...`: command wrapper asserting failure.
- `$SUDO_HELPER`: privilege elevation wrapper used for filesystem operations.
- `$TOP/btrfs`: btrfs CLI binary under test.
- `$TEST_MNT`: mountpoint root used for path scenarios.

## Dependencies
- Shared shell test framework via `$TEST_TOP/common`.
- Functional `btrfs` CLI binary at `$TOP/btrfs`.
- Root-capable execution path (`$SUDO_HELPER`) and test block device provisioning.
- Standard utilities: `stat`, `find`.

## Integration Role
- Located in Btrfs CLI regression tests (`tests/cli-tests/...`).
- Exercises user-visible semantics for subvolume creation under:
  - top-level paths,
  - nested non-existing directories,
  - repeated `-p` creation where intermediate path already exists,
  - creation inside existing subvolumes,
  - unclean paths with repeated slashes and `.` / `..` components.
- Provides guardrails for path handling regressions in `subvolume create -p` logic.

## Risks / Edge Cases
- Comment typo (`# Uncleal path`) indicates minor maintenance noise.
- Relies on environment correctness from shared harness; local debugging is harder without understanding `common` wrappers.
- Path normalization assertions are indirect (via `stat`), so this test verifies end state but not specific internal normalization steps.
- `run_check find "$TEST_MNT" -ls` can produce verbose output and may be fragile if output expectations change in surrounding tooling.

## Study Notes
- Negative control is explicit: `subvolume create` without `-p` on `dir1/subv1` must fail.
- Positive controls cover both creation of missing parent dirs and idempotent behavior when some parents already exist.
- Script confirms created objects by `stat` on expected normalized paths (e.g., `dir2/subv1`, `dir3/subv3`).
- Test scope is functional CLI behavior, not performance or permission matrix validation.
