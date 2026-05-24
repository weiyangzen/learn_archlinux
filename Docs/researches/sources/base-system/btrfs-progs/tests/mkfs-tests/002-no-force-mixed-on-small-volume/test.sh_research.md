# Research: sources/base-system/btrfs-progs/tests/mkfs-tests/002-no-force-mixed-on-small-volume/test.sh

Source group: `group-001095-20aab90e4230`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/base-system/btrfs-progs/tests/mkfs-tests/002-no-force-mixed-on-small-volume/test.sh`

### Purpose
Regression test for `mkfs.btrfs`: ensures small-volume creation no longer *forces* mixed block groups (`Data+Metadata`) by default.

### Important Symbols / Configuration
- `source "$TEST_TOP/common"`: imports shared test harness helpers and env (`$TOP`, `$TEST_DEV`, failure/report helpers).
- `check_prereq mkfs.btrfs`: skips/fails early if mkfs tool is unavailable.
- `setup_root_helper`: prepares root-required execution path for filesystem operations.
- `run_check_stdout "$TOP/mkfs.btrfs" -b 512M -n 64k -f "$TEST_DEV"`:
  - `-b 512M`: target small filesystem size.
  - `-n 64k`: metadata node size setting used in this scenario.
  - `-f`: force overwrite target device.
- `grep -E 'Data|Metadata'`: extracts allocation summary lines from mkfs output.
- Validation:
  - `grep -q -v 'Data+Metadata:'` on captured lines means “at least one line is not mixed”.
  - Fails via `_fail` if output appears fully mixed.

### Dependencies
- External binary: `mkfs.btrfs` from `btrfs-progs`.
- Test framework from `tests/common` (via `$TEST_TOP/common`).
- Shell utilities: `grep`, `bash`.
- Writable test block device/path in `$TEST_DEV`.

### Integration Role
Part of mkfs test suite (`mkfs-tests`) guarding behavior changes around block-group layout defaults. It protects against regressions that would reintroduce automatic mixed-bg layout for small filesystems.

### Risks / Fragility
- Output-format coupling: relies on mkfs human-readable stdout containing `Data`, `Metadata`, and exact `Data+Metadata:` token.
- `grep -v` logic is indirect; passes if *any* non-mixed line exists, which assumes current mkfs summary format.
- Environment sensitivity: requires proper root helper/device setup; failures may reflect harness/device issues, not mkfs logic.

### Study Notes
- To understand intent deeply, compare with older tests/commits that previously expected forced mixed-bg on small volumes.
- Verify current mkfs defaults and thresholds in source/options parsing; this test checks observable output, not internal flags.
- If this test starts flaking, inspect mkfs output wording changes before assuming semantic regression.

