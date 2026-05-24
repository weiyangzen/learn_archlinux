# Research: sources/base-system/e2fsprogs/tests/r_min_itable/image.gz

Source group: `group-001919-3d59e87efc2e`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/base-system/e2fsprogs/tests/r_min_itable/expect`
- **Purpose:** Golden output for the `r_min_itable` regression test; defines exact expected log after shrinking a filesystem with `resize2fs -M` and then checking it with `fsck`.
- **Important symbols/configuration:** Encodes expected resized size (`1124` 1k blocks), expected fsck pass sequence, and expected final inode/block usage summary.
- **Dependencies:** Coupled to `resize2fs` and `fsck/e2fsck` output format; also implicitly coupled to `filter.sed` normalization behavior.
- **Integration role:** `script` writes runtime log, filters it, then `cmp -s` compares against this file to decide pass/fail.
- **Risks:** Fragile against tool-version output wording/ordering changes; any localization or format drift can fail test without functional regression.
- **Study notes:** The expected state validates a corner case where minimum resize lands near inode table placement constraints.

### `sources/base-system/e2fsprogs/tests/r_min_itable/image.gz`
- **Purpose:** Compressed filesystem fixture used as test input image.
- **Important symbols/configuration:** Not human-readable in this form; consumed by `gunzip < image.gz > $TMPFILE` in the test script.
- **Dependencies:** Requires `gunzip`; content must match assumptions in `expect` (filesystem topology and metadata layout).
- **Integration role:** Provides deterministic starting filesystem state that triggers the targeted `resize2fs -M` behavior.
- **Risks:** Binary fixture opacity makes review/audit hard; accidental regeneration with different mkfs/e2fsprogs versions could silently change behavior.
- **Study notes:** To inspect further, decompress and probe with `dumpe2fs/debugfs` to confirm inode table position in the last block group.

### `sources/base-system/e2fsprogs/tests/r_min_itable/name`
- **Purpose:** Human-readable test title/description.
- **Important symbols/configuration:** “`resize2fs -M with inode table in middle of last block group`” states the specific edge case under test.
- **Dependencies:** Used by harness reporting (`$test_description`).
- **Integration role:** Provides context in pass/fail output and skip messages.
- **Risks:** If stale/inaccurate, can mislead triage even when test logic is correct.
- **Study notes:** Confirms this is a targeted regression for block-group/inode-table placement interactions during minimum-size shrink.

### `sources/base-system/e2fsprogs/tests/r_min_itable/script`
- **Purpose:** Executes the regression scenario end-to-end: precheck tools, unpack image, run `resize2fs -M`, run fsck, normalize output, compare with expected.
- **Important symbols/configuration:**  
  - Tool/env vars: `$RESIZE2FS_EXE`, `$DEBUGFS_EXE`, `$RESIZE2FS`, `$FSCK`, `$cmd_dir/filter.sed`.  
  - Files: `$IMAGE`, `$TMPFILE`, `$OUT.new`, `$OUT`, `$EXP`.  
  - Fsck options: `FSCK_OPT=-yf` and explicit `-N test_filesys`.
- **Dependencies:** Shell test harness variables (`$test_name`, `$test_description`, `$test_dir`, `$DIFF_OPTS`), `gunzip`, `sed`, `cmp`, `diff`, resize/fsck binaries.
- **Integration role:** Core test driver for this case; creates `.ok` marker on success or `.failed` diff artifact on mismatch.
- **Risks:**  
  - **Status bug:** fsck exit line reuses previous `status` (from resize) because status is not refreshed after `$FSCK ...`; reported fsck status may be incorrect.  
  - Skip gate checks `$RESIZE2FS_EXE`/`$DEBUGFS_EXE` executability but execution uses `$RESIZE2FS`/`$FSCK`; mismatch can cause confusing failures depending on harness wiring.  
  - Behavior may vary across fsck implementations/options (`-N` semantics and output).
- **Study notes:** This test is output-driven; understanding `filter.sed` is important to know which output differences are intentionally normalized vs treated as regressions.

