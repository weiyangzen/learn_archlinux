# Research: sources/base-system/btrfs-progs/tests/mkfs-tests/004-rootdir-keeps-size/test.sh

Source group: `group-001097-aed06450be41`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE: `sources/base-system/btrfs-progs/tests/mkfs-tests/004-rootdir-keeps-size/test.sh`

**Purpose**
- Regression test ensuring `mkfs.btrfs` with `--rootdir` does not alter the backing image file size after formatting.

**Important symbols / configuration**
- `source "$TEST_TOP/common"`: pulls shared test harness helpers and environment.
- `check_prereq mkfs.btrfs`: skips/fails early if formatter is unavailable.
- `prepare_test_dev`: sets up `$TEST_DEV` test image/device path.
- `test_mkfs_with_size(size)`: core helper:
  - `truncate -s"$size" "$TEST_DEV"` sets initial image size.
  - `stat --format=%s` captures byte size before/after mkfs.
  - `run_check_mkfs_test_dev --rootdir "$INTERNAL_BIN/Documentation"` runs mkfs against test dev with populated rootdir.
  - `_fail` triggers explicit failure on size drift.
- Test matrix: `128M`, `256M`, `512M`, `1G`, `2G`.

**Dependencies**
- Bash + coreutils (`truncate`, `stat`).
- Test framework functions from `common` (`run_check`, `run_check_stdout`, `run_check_mkfs_test_dev`, `_fail`, etc.).
- Internal fixture path: `$INTERNAL_BIN/Documentation`.

**Integration role**
- Part of `mkfs-tests`; validates mkfs behavior stability across multiple image sizes.
- Guards against formatter behavior that may unexpectedly resize sparse files/dev images during rootdir population.

**Risks / gaps**
- Comment references `--rootsize`, but invocation here uses `--rootdir`; if `--rootsize` behavior is intended, coverage may be indirect or incomplete.
- Only checks final byte size equality; does not verify filesystem contents or metadata correctness.
- Relies on harness defaults (unknown from this file) for mkfs options and cleanup.

**Study notes**
- To understand intent fully, inspect `run_check_mkfs_test_dev` in shared `common` to confirm whether `--rootsize` is injected automatically.
- Compare neighboring mkfs tests for explicit `--rootsize` usage and expected semantics.

