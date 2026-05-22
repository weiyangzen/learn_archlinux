# Research: sources/base-system/btrfs-progs/tests/fsck-tests/013-extent-tree-rebuild/test.sh

## Purpose
This test validates that `btrfs check --repair --force --init-extent-tree` can rebuild a corrupted extent tree on a test filesystem. It intentionally corrupts the extent root node and verifies the repair path restores a checkable filesystem.

## Important Symbols / Config
- `source "$TEST_TOP/common"`: Imports the btrfs-progs test harness helpers and shared environment.
- `check_prereq btrfs-corrupt-block|mkfs.btrfs|btrfs`: Hard prerequisites; test is skipped/fails early if tooling is missing.
- `setup_root_helper`, `prepare_test_dev`: Establish privileged execution helper and disposable block device context.
- `test_extent_tree_rebuild()`: Main scenario function.
- `generate_dataset small`: Seeds filesystem with non-trivial data before corruption.
- Snapshot loop (`seq 1 100` + `btrfs sub snapshot`): Increases metadata/extent tree complexity to make rebuild meaningful.
- `extent_root_bytenr=... dump-tree -r ... | grep extent | awk '{print $7}'`: Extracts extent root bytenr for targeted corruption.
- `btrfs-corrupt-block -l "$extent_root_bytenr" -b 4096`: Damages one 4KiB block at the extent root location.
- Validation flow:
  - plain `btrfs check` must fail after corruption,
  - repair command with `--init-extent-tree` must succeed,
  - final plain `btrfs check` must succeed.

## Dependencies
- Test harness functions/variables from `common` (`run_check_*`, `_fail`, `TEST_DEV`, `TEST_MNT`, `SUDO_HELPER`, `TOP`, `INTERNAL_BIN`).
- External binaries: `btrfs`, `mkfs.btrfs`, `btrfs-corrupt-block`, plus shell tools `grep`, `awk`, `seq`.
- Root-capable environment (direct or via configured sudo helper).

## Integration Role
- Located under `fsck-tests`, this is a destructive integrity-repair regression test for btrfs-progs.
- Exercises a specific repair mode (`--init-extent-tree`) likely used when extent tree metadata is unrecoverable by normal check.
- Helps prevent regressions where corruption is either not detected or not repairable by the advertised recovery path.

## Risks / Fragility
- Parsing fragility: `dump-tree | grep extent | awk '{print $7}'` depends on output format stability and may capture unexpected lines if format changes.
- Backtick command substitution is legacy style; nested quoting/whitespace issues are harder to debug than `$(...)`.
- Assumes corrupted block size `4096` matches valid node layout for the test device and build config.
- Repair flags are aggressive (`--repair --force`); safe in disposable test contexts only.

## Study Notes
- Test intent is three-phase: create rich metadata -> inject precise corruption -> verify fail/repair/success sequence.
- The explicit assertion that plain `check` fails before repair is critical; it verifies the corruption injection actually hit the target.
- Snapshot fan-out (`100`) is a practical way to inflate metadata pressure without large file payloads.
