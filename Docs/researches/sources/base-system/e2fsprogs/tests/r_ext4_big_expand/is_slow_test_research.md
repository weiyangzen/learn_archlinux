# Research: sources/base-system/e2fsprogs/tests/r_ext4_big_expand/is_slow_test

Source group: `group-001913-3a3b02b8df35`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE: `sources/base-system/e2fsprogs/tests/r_ext4_big_expand/is_slow_test`

- **Purpose**: File content is empty in the provided view. Likely acts as a presence/marker file (inferred from name) to classify this test as slow.
- **Important symbols/configuration**: None present.
- **Dependencies**: None explicit in file body.
- **Integration role**: If consumed by the test harness, this would be metadata-level integration rather than executable logic.
- **Risks**: Behavior depends entirely on external harness conventions; with no inline documentation, intent is implicit and easy to miss.
- **Study notes**: Confirm in surrounding test framework whether `is_slow_test` is checked by filename existence.

### FILE: `sources/base-system/e2fsprogs/tests/r_ext4_big_expand/script`

- **Purpose**: Runs an ext4 resize stress test for very large filesystem growth (`512M -> 2T`) and reports `ok/skipped/failed`.
- **Important symbols/configuration**:
  - `test_description="very large fs growth using ext4"`
  - Binary checks: `$RESIZE2FS_EXE`, `$DEBUGFS_EXE`
  - Test parameters: `FEATURES="-t ext4"`, `SIZE_1=512M`, `SIZE_2=2T`
  - Output/control: `LOG=$test_name.log`, `E2FSCK=../e2fsck/e2fsck`
  - Platform gate: skips on `Darwin`, `GNU`, `FreeBSD`
  - Sources shared helper: `. $cmd_dir/scripts/resize_test`, then calls `resize_test`
- **Dependencies**:
  - External tools: `resize2fs`, `debugfs`, `uname`, shell test harness variables (`$test_name`, `$cmd_dir`)
  - Shared script: `scripts/resize_test`
  - Sparse-file / large-file capability on host filesystem
- **Integration role**:
  - Part of e2fsprogs test suite, delegating core logic to common `resize_test` helper while setting scenario-specific knobs.
  - Produces harness artifacts: touches `$test_name.ok` on pass/skip, links log to `$test_name.failed` on failure.
- **Risks**:
  - Very large target size (2T) may fail in constrained CI/storage backends.
  - OS-based skip list may miss other incompatible environments.
  - Reliance on return code `111` as “no large sparse files” contract with helper script.
  - Hardcoded relative `E2FSCK` path can break if layout changes.
- **Study notes**:
  - To fully understand execution semantics, inspect `scripts/resize_test` (especially RC meanings, image creation strategy, and use of `FEATURES/SIZE_*` variables).
  - Verify how harness consumes `.ok` and `.failed` markers and whether `is_slow_test` affects scheduling/selection.

