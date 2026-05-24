# Folder Research: sources/base-system/btrfs-progs/tests/cli-tests/002-balance-full-no-filters

This folder-level research note was generated from completed per-file research artifacts.

## Coverage

- Direct files: 1
- Recursive files: 1
- Direct child folders: 0

## Direct Child Folders

- None

## Direct File Signals

### `sources/base-system/btrfs-progs/tests/cli-tests/002-balance-full-no-filters/test.sh`

- Status: `OK`
- This CLI test validates `btrfs balance` behavior for full-balance invocations without explicit filters. It checks that both explicit `--full-balance` and default `balance start` succeed, and that background full-balan...
- - `source "$TEST_TOP/common"`: imports the btrfs test harness helpers and shared environment.


## Integration Notes

- Folder role is inferred from source-tree position, child folders, and direct per-file research notes.
- Use child folder reports for deeper subsystem detail when this folder has many descendants.
- Risk and test signals are inherited from direct file research notes and should be checked at file level for exact evidence.
