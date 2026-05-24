# Research: sources/base-system/e2fsprogs/tests/f_extent_too_deep/expect.2

Source group: `group-001697-f2f833d52ab7`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/base-system/e2fsprogs/tests/f_extent_too_deep/expect.1`
- **Purpose**: Golden output for the first fsck pass on a crafted filesystem whose extent tree is intentionally over-deep.
- **Important symbols/configuration**: 
  - `debugfs: ex /a` dump shows depth chain from `0/7` to `7/7`.
  - Diagnostic: `Inode 12 extent tree could be more shallow (7; could be <= 4)`.
  - Repair interaction is expected (`Fix? yes`), and filesystem modification banner appears.
  - Expected `Exit status is 1` (non-zero on first corrective pass).
- **Dependencies**: Output shape depends on `debugfs`, `e2fsck`, and the test harness filter (`filter.sed`) preserving key semantic lines.
- **Integration role**: Validates detection + auto-fix path for inefficient extent depth in pass 1/1E.
- **Risks**: Fragile against wording/format changes in tool output; inode numbers and extent print formatting are tightly coupled to fixture image.
- **Study notes**: Confirms behavior contract: first run finds issue, offers fix, modifies FS, returns status indicating correction was needed.

### `sources/base-system/e2fsprogs/tests/f_extent_too_deep/expect.2`
- **Purpose**: Golden output for second fsck pass after repair.
- **Important symbols/configuration**:
  - No repair prompts; all fsck passes complete cleanly.
  - Expected `Exit status is 0`.
  - `debugfs ex /a` now shows shallow extent tree (`0/0 ... 10 - 10`).
- **Dependencies**: Same `debugfs`/`e2fsck`/filter pipeline as pass 1.
- **Integration role**: Verifies idempotence and post-fix steady state.
- **Risks**: Output-format drift can break compare even if behavior is correct.
- **Study notes**: Complements `expect.1` to enforce two-phase invariant: detect/fix first, clean second.

### `sources/base-system/e2fsprogs/tests/f_extent_too_deep/image.gz`
- **Purpose**: Compressed test filesystem image used as reproducible input fixture.
- **Important symbols/configuration**: Consumed via `gunzip < $IMAGE > $TMPFILE` in script (unless `SKIP_GUNZIP=true`).
- **Dependencies**: Requires `gunzip`; interpreted by `debugfs` and `e2fsck`.
- **Integration role**: Encodes the over-deep extent-tree condition the test exercises.
- **Risks**: Binary fixture is opaque in-source view; corruption or regeneration with different tool versions could invalidate expected logs.
- **Study notes**: Treat as canonical artifact; behavioral understanding comes from expectations and script flow, not direct textual inspection.

### `sources/base-system/e2fsprogs/tests/f_extent_too_deep/name`
- **Purpose**: Human-readable test label: `extent tree is deeper than it needs to be`.
- **Important symbols/configuration**: Single-line description string.
- **Dependencies**: Used by harness/reporting paths that display test names/descriptions.
- **Integration role**: Documents intent for test listings and failure messages.
- **Risks**: Minimal technical risk; wording changes can affect report matching workflows.
- **Study notes**: Aligns directly with `expect.1` diagnostic content.

### `sources/base-system/e2fsprogs/tests/f_extent_too_deep/script`
- **Purpose**: Test driver orchestrating image prep, first fsck run, optional second fsck run, and output verification against expected files.
- **Important symbols/configuration**:
  - Default setup: `IMAGE`, `FSCK_OPT=-yf`, `SECOND_FSCK_OPT=-yf`, output paths, expected paths.
  - Supports compressed expectations (`expect.1.gz`/`expect.2.gz`) with temporary decompression.
  - Execution flow:
    - Optionally gunzip image to `$TMPFILE`.
    - Run `debugfs` command `ex /a` before first fsck.
    - Run first fsck, append `Exit status is $status`, filter output.
    - Run second fsck unless `ONE_PASS_ONLY=true`, then `debugfs ex /a` again.
  - Verification controls: `SKIP_VERIFY`, `PASS_ZERO`, `DIFF_OPTS`.
  - Cleanup controls: `SKIP_CLEANUP`, env unsets at end.
- **Dependencies**: Shell utilities (`gunzip`, `sed`, `cmp`, `diff`, `rm`, `touch`), plus harness-provided vars/tools (`$FSCK`, `$DEBUGFS`, `$cmd_dir/filter.sed`, `$TMPFILE`, `$test_name`, `$test_dir`).
- **Integration role**: Standardized e2fsprogs regression harness pattern for “fix on first pass, clean on second pass” filesystem checks.
- **Risks**:
  - Heavy reliance on environment variables and external harness setup.
  - Output-compare strictness can cause false failures from benign formatting changes.
  - `eval $PREP_CMD` / `eval $AFTER_CMD` allow flexible hooks but can introduce side effects.
- **Study notes**:
  - Key assertion is dual-log comparison (`OUT1` vs `EXP1`, `OUT2` vs `EXP2`).
  - Exit-status capture is part of correctness, not just informational logging.
  - Script is reusable pattern for many fsck regression cases with toggles for one-pass and custom prep/cleanup hooks.

