# Research: sources/base-system/e2fsprogs/tests/f_illbbitmap/image.gz

Source group: `group-001720-7cf74d0d44b3`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE: `sources/base-system/e2fsprogs/tests/f_illbbitmap/expect.1`
- **Purpose**: Golden output for the first `e2fsck` pass on a deliberately corrupted filesystem where group 0 block bitmap points outside its group.
- **Important symbols/configuration**:
  - Error signatures: `ext2fs_check_desc: Corrupt group descriptor`, `Block bitmap for group 0 is not in group`.
  - Interactive repair choices expected as `yes` (consistent with default `FSCK_OPT=-yf` in harness).
  - Expected first-run outcome: filesystem modified, `Exit status is 1`.
  - Includes UUID creation line, relocation of block bitmap to block `4`, and bitmap fix deltas.
- **Dependencies**:
  - Matched by `tests/run_e2fsck` against `$OUT1` via `cmp`.
  - Depends on stable/filtered `e2fsck` text format (`tests/filter.sed` is applied before compare).
- **Integration role**: Verifies detection + successful repair path for this corruption class during first pass.
- **Risks**:
  - Brittle to output wording/order changes in `e2fsck`.
  - Potential sensitivity to feature/config differences that alter prompts or bitmap diff formatting.
- **Study notes**:
  - This fixture specifically exercises relocation + subsequent bitmap/inode bitmap normalization, not just checksum correction.

### FILE: `sources/base-system/e2fsprogs/tests/f_illbbitmap/expect.2`
- **Purpose**: Golden output for second `e2fsck` pass after repairs from pass 1.
- **Important symbols/configuration**:
  - Only normal Pass 1..5 lines.
  - No repair prompts/differences.
  - Expected clean result: `Exit status is 0`.
- **Dependencies**:
  - Compared as `$OUT2` in `run_e2fsck` second invocation (`SECOND_FSCK_OPT=-yf` default).
- **Integration role**: Confirms idempotence and post-repair consistency.
- **Risks**:
  - Also text-fragile if pass logging format changes.
- **Study notes**:
  - First-pass/second-pass pair encodes the core regression contract from `tests/README`: fix once, then clean.

### FILE: `sources/base-system/e2fsprogs/tests/f_illbbitmap/image.gz`
- **Purpose**: Compressed ext2 test image containing the targeted corruption scenario.
- **Important symbols/configuration**:
  - `gzip -l`: compressed `357` bytes, uncompressed `103424` bytes.
  - `file` on decompressed content: `Linux ... ext2 filesystem data`.
  - Filesystem UUID is all-zero (`00000000-0000-0000-0000-000000000000`), matching `expect.1` UUID-generation behavior.
- **Dependencies**:
  - Default image input for `run_e2fsck` (`IMAGE=$test_dir/image.gz`, then `gunzip > $TMPFILE`).
- **Integration role**: Provides reproducible corrupt on-disk metadata state that triggers this exact repair flow.
- **Risks**:
  - Binary fixture is opaque in review; corruption intent must be inferred from expected logs.
  - Any unintended regeneration could silently change behavior and invalidate both expects.
- **Study notes**:
  - Very small image suggests a minimal repro case, useful for fast regression cycles.

### FILE: `sources/base-system/e2fsprogs/tests/f_illbbitmap/name`
- **Purpose**: Human-readable test label (`illegal block bitmap`).
- **Important symbols/configuration**:
  - Single-line description used by test reporting tooling.
- **Dependencies**:
  - Consumed by standard test harness metadata/display flow (no custom script in this test directory).
- **Integration role**: Improves failure readability and categorization in suite output.
- **Risks**:
  - Low technical risk; naming drift can reduce discoverability when triaging related failures.
- **Study notes**:
  - Name aligns tightly with the primary first-pass error condition in `expect.1`.

