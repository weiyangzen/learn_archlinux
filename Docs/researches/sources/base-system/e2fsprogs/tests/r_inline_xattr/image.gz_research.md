# Research: sources/base-system/e2fsprogs/tests/r_inline_xattr/image.gz

Source group: `group-001917-1898c1c82dd5`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/base-system/e2fsprogs/tests/r_inline_xattr/expect`
- **Purpose**: Golden output for the `r_inline_xattr` regression test; verifies `resize2fs` preserves an inline xattr (`user.name="propervalue"`) across resize/shrink.
- **Important symbols/config**: Captures command transcript style (`debugfs ...`, `resize2fs test.img 5M`), expected inode/xattr lines, and `Exit status is 0` checks.
- **Dependencies**: Must match formatting emitted by `debugfs`, `resize2fs`, and test harness filtering (`filter.sed`).
- **Integration role**: `script` compares generated log (`cmp -s`) against this file to decide pass/fail.
- **Risks**: Brittle to output-format drift (tool version/localization changes); inode number change (`1550` -> `12`) is expected here and may vary if fixture changes.
- **Study notes**: Core invariant is value preservation of inline xattr, not inode identity.

### `sources/base-system/e2fsprogs/tests/r_inline_xattr/image.gz`
- **Purpose**: Compressed filesystem fixture used as test input (`gunzip < image.gz > $TMPFILE`).
- **Important symbols/config**: Binary blob only; likely contains a prepared ext* image with a file named `file` carrying inline xattr `user.name`.
- **Dependencies**: Requires `gunzip`; consumed by `debugfs`/`resize2fs` during test run.
- **Integration role**: Provides deterministic on-disk state so the script can validate xattr persistence through resize.
- **Risks**: Opaque binary fixture is hard to review; regenerating it can silently change inode layout/output and break `expect`.
- **Study notes**: Treat as test data artifact; behavior is inferred from script/expect, not human-readable content.

### `sources/base-system/e2fsprogs/tests/r_inline_xattr/name`
- **Purpose**: Human-readable test description shown by harness.
- **Important symbols/config**: Text: “shrinking filesystem with in-inode extended attributes”.
- **Dependencies**: Referenced via `$test_description` in script status messages.
- **Integration role**: Improves test-report readability (`ok/failed/skipped` lines).
- **Risks**: Wording says “shrinking”; script uses `resize2fs ... 5M` (fits shrink semantics only if source image is larger).
- **Study notes**: Keep description aligned with actual test action to avoid confusion in CI logs.

### `sources/base-system/e2fsprogs/tests/r_inline_xattr/script`
- **Purpose**: End-to-end regression test driver for inline xattr survival after filesystem resize.
- **Important symbols/config**:
  - Executable gate: `$RESIZE2FS_EXE`, `$DEBUGFS_EXE` skip logic.
  - Inputs/outputs: `IMAGE`, `TMPFILE`, `OUT`, `EXP`.
  - Commands under test: `$DEBUGFS -R "stat file"`, `$RESIZE2FS $TMPFILE 5M`.
  - Match filtering: `grep -E "^Inode|in inode body|user.name \("` plus `sed -f $cmd_dir/filter.sed`.
  - Verification: `cmp -s $OUT $EXP`, `diff` on failure.
- **Dependencies**: Shell harness variables (`$test_name`, `$test_dir`, `$cmd_dir`, `$DIFF_OPTS`, `$TMPFILE`), `gunzip`, `debugfs`, `resize2fs`, `sed`, `cmp`, `diff`.
- **Integration role**: Produces normalized transcript and enforces exact expected behavior in e2fsprogs test suite.
- **Risks**:
  - High sensitivity to textual output changes in tooling.
  - Assumes target file name `file` exists in fixture.
  - Cleanup (`rm $TMPFILE $OUT.new`) is non-trapped; interrupted runs may leave artifacts.
- **Study notes**: Assertion is twofold: command success (`status=0`) and xattr content stability pre/post resize, even if inode number changes.

