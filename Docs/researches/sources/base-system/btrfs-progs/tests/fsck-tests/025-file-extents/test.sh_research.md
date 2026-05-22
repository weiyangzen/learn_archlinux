# Research: sources/base-system/btrfs-progs/tests/fsck-tests/025-file-extents/test.sh

## Purpose
This test script validates that `btrfs check` handles several file-extent edge cases without reporting false corruption alerts. It focuses on historical low-memory (`btrfs check` lowmem path) false positives or silent failures around extent/csum interpretation.

## Important Symbols / Configuration
- `source "$TEST_TOP/common"`: pulls the test framework helpers and shared environment.
- Prereq gates:
  - `check_prereq btrfs`, `mkfs.btrfs`, `btrfstune`
  - `check_global_prereq dd`, `fallocate`, `truncate`
- Test environment setup:
  - `setup_root_helper`
  - `prepare_test_dev 128M`
- Core helpers used in all cases:
  - `run_check_mkfs_test_dev`
  - `run_check_mount_test_dev` (with optional mount options)
  - `run_check_umount_test_dev`
  - `run_check "$TOP/btrfs" check "$TEST_DEV"`
- Test functions:
  - `test_partial_write_into_prealloc()`
  - `test_compressed_inline_extent()`
  - `test_hole_extent_with_no_holes_flag()`

## Dependencies
- Internal test harness from `tests/common` (indirect via `$TEST_TOP/common`).
- Btrfs userland binaries under test tree (`$TOP/btrfs`, `$TOP/btrfstune`) and system tools (`dd`, `fallocate`, `truncate`).
- Privileged execution via `$SUDO_HELPER` for filesystem operations.

## Integration Role
- Belongs to `btrfs-progs` `fsck-tests` suite and acts as a regression guard for extent-validation behavior in `btrfs check`.
- Covers three targeted scenarios:
  - Partial overwrite inside a preallocated extent (checksum range correctness).
  - Compressed inline extent (`compress=lzo,max_inline=2048`) for inline-size validation.
  - Hole extent after enabling `NO_HOLES` incompat feature with `btrfstune -n`.
- Runs the three tests sequentially at script end; any `run_check` failure should fail the case.

## Risks / Fragility
- Uses `/dev/null` as input for `dd` in inline-extent case; behavior is intentional but non-obvious and could confuse maintainers expecting real payload writes.
- Sensitive to tool availability and privilege setup; failures may be environmental rather than product regressions.
- Comments mention lowmem-specific failures, but the invocation does not explicitly force lowmem mode, so coverage depends on current `btrfs check` behavior/defaults.

## Study Notes
- This script is primarily a regression sentinel for historical checker false alerts, not a broad integrity test.
- The `NO_HOLES` scenario is important because feature-flag transitions can legitimately coexist with hole-like file layout and should not be flagged as corruption.
- The test device size (`128M`) is minimal and chosen for fast CI/runtime while still creating relevant extent metadata transitions.
