# Research: `sources/base-system/btrfs-progs/tests/misc-tests/038-backup-root-corruption/test.sh`

## Purpose
This test validates Btrfs recovery behavior when the current root pointer is corrupted. It confirms that:
- normal mount fails after targeted corruption of the main root generation field, and
- mounting with `usebackuproot` succeeds and causes backup-root slot rotation/overwrite as expected.

## Important Symbols And Config
- `source "$TEST_TOP/common"`: imports the btrfs-progs test harness helpers and globals.
- Prereq checks: `mkfs.btrfs`, `btrfs`, `btrfs-corrupt-block`.
- Environment/test helpers:
  - `setup_root_helper`, `prepare_test_dev`
  - `run_check_mkfs_test_dev`, `run_check_mount_test_dev`, `run_check_umount_test_dev`
  - `run_check`, `run_mustfail`, `_log`, `_fail`
- Local function `dump_super()`:
  - Runs `$TOP/btrfs inspect-internal dump-super -f "$TEST_DEV"` directly to avoid noisy helper logging.
- Key computed variables:
  - `main_root_ptr`: current superblock root by parsing `dump-super`.
  - `cur_gen`, `backup_gen`: current generation and previous generation target.
  - `slot_num`: backup slot index (adjusted to 0-based test output format).
  - `backup_new_root_ptr`: backup slot root pointer after backup-root mount cycle.

## Dependencies
- Runtime binaries/tools:
  - `mkfs.btrfs`, `btrfs`, `btrfs-corrupt-block`
  - `mount`, `awk`, `grep`, `cut`
- Test harness-provided vars:
  - `TEST_TOP`, `TOP`, `INTERNAL_BIN`, `TEST_DEV`, `TEST_MNT`, `SUDO_HELPER`
- Requires root-capable execution path through harness (`setup_root_helper` + `SUDO_HELPER`).

## Integration Role
- Location indicates this is a misc regression test in btrfs-progs.
- It exercises interaction between:
  - on-disk superblock backup root ring (4-slot behavior),
  - mount fallback option `-o usebackuproot`,
  - metadata corruption handling via internal corruption tool.
- Acts as a guard against regressions where backup roots are not properly rewritten after recovery mount/unmount transactions.

## Risks And Fragility
- Parsing fragility:
  - relies on exact `dump-super` textual formatting (`root\t`, `generation`, `backup_tree_root`, `gen:`).
  - output format changes can break test parsing without filesystem behavior regression.
- Assumes a 4-slot backup rotation (`% 4`) and specific transaction progression after mount/unmount.
- Numeric comparisons use `-ne`; malformed parse output could cause shell test errors.
- Uses previous generation lookup (`cur_gen - 1`); if generation sequencing differs unexpectedly, slot discovery may fail.

## Study Notes
- Test flow:
  1. Create fs, mount, create file, unmount to ensure backup roots exist.
  2. Parse current root and target backup slot matching previous generation.
  3. Corrupt main root generation field at `main_root_ptr`.
  4. Verify normal mount fails.
  5. Mount with `usebackuproot`, unmount to commit transaction.
  6. Recompute expected rotated slot and assert that slot now points to the new main root.
- Core assertion: successful backup-root recovery must also propagate updated root info into the correct backup slot.
