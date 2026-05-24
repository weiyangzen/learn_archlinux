# Research: sources/base-system/e2fsprogs/tests/f_orphan_dotdot_ft/expect.2

Source group: `group-001764-642c62d5667b`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/base-system/e2fsprogs/tests/f_orphan_dotdot_ft/expect.1`

- **Purpose**: Golden output for the **first** `e2fsck` pass on the corrupted fixture image; verifies that fsck detects and repairs the targeted corruption.
- **Important symbols/configuration**:
  - Pass-by-pass fsck transcript (Pass 1..5).
  - Key mismatches: directory-entry filetype corrections (`was 2, should be 6`) for `dir` and orphaned `..` entries.
  - Inodes called out: `12` (special inode size/i_blocks), orphaned dirs `13/14/15`, refcount fixes on `2,12,13,14,15`.
  - Expected outcome: `FILE SYSTEM WAS MODIFIED`, final `Exit status is 1`.
- **Dependencies**:
  - Compared by test harness (`run_e2fsck` + `cmp`) after `filter.sed` normalization.
  - Implicitly tied to exact on-disk fixture state from `image.gz`.
- **Integration role**: Asserts the regression behavior “broken image -> fsck repairs + nonzero status”.
- **Risks**:
  - Highly text-fragile: message wording/order changes in `e2fsck` can fail test even if behavior is correct.
  - Numeric counters/inode references are fixture-specific; regenerating image may invalidate expectations.
- **Study notes**:
  - This file encodes the regression signal: `..` filetype in orphaned directories must be fixed and connectivity/refcounts reconciled.
  - `Exit status 1` here is expected and semantically meaningful (modifications performed).

## FILE: `sources/base-system/e2fsprogs/tests/f_orphan_dotdot_ft/expect.2`

- **Purpose**: Golden output for the **second** `e2fsck` pass after repairs; verifies clean/idempotent state.
- **Important symbols/configuration**:
  - Only pass banners and filesystem summary remain.
  - Expected outcome: `Exit status is 0`.
- **Dependencies**:
  - Same harness flow as `expect.1`; second invocation uses `SECOND_FSCK_OPT` (default `-yf`).
- **Integration role**: Confirms “post-repair recheck is clean” invariant.
- **Risks**:
  - Also text-fragile for formatting changes in fsck output.
  - If first-pass repair semantics change, this file will diverge quickly.
- **Study notes**:
  - Pairing with `expect.1` is essential: first proves detection+repair, second proves stability.

## FILE: `sources/base-system/e2fsprogs/tests/f_orphan_dotdot_ft/image.gz`

- **Purpose**: Compressed filesystem fixture that reproduces the orphaned-`..` filetype scenario.
- **Important symbols/configuration**:
  - Gzip member name: `image`.
  - Compressed size: `590` bytes; uncompressed size: `102400` bytes (100 KiB).
  - SHA-256: `63e4636a7fd90de23bfbd9f27b68b271e2b856c9a6673e3772fc72a9d0ae1ee3`.
- **Dependencies**:
  - Consumed by `run_e2fsck` via `gunzip < $IMAGE > $TMPFILE`.
  - Behavior depends on e2fsck/ext filesystem parsing logic and test filter pipeline.
- **Integration role**: Canonical binary input that drives both expected transcripts.
- **Risks**:
  - Binary fixtures are opaque in code review; accidental corruption is hard to notice without checksum/behavioral re-run.
  - Recreating fixture can shift inode topology and invalidate both expect files.
- **Study notes**:
  - Treat as immutable regression artifact unless intentionally re-baselining expected fsck behavior.

## FILE: `sources/base-system/e2fsprogs/tests/f_orphan_dotdot_ft/name`

- **Purpose**: Human-readable test description string.
- **Important symbols/configuration**:
  - Content: `filetype of .. in orphaned directories`.
- **Dependencies**:
  - Loaded by `tests/test_one.in` (`test_description=\`cat $test_dir/name\``) and shown in pass/fail output.
- **Integration role**: Improves test reporting/debug triage; does not alter fsck execution semantics.
- **Risks**:
  - Low functional risk; mainly affects discoverability and CI readability.
- **Study notes**:
  - Keep concise and behavior-specific; this one accurately captures the regression target.

