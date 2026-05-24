# Research: sources/base-system/e2fsprogs/tests/f_bad_bmap_csum/expect.1

Source group: `group-001601-2700fc2a3a70`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE: `sources/base-system/e2fsprogs/tests/f_bad_bmap_csum/expect.1`
- **Purpose**: Golden expected output for the first `e2fsck` pass on a deliberately corrupted filesystem image.
- **Important symbols/config**:
  - Detects invalid **block group descriptor checksum** and prompts `Fix? yes`.
  - Specific mismatch recorded: `Group descriptor 0 checksum is 0x4972, should be 0x7074`.
  - Reports bitmap checksum mismatches for **inode bitmap** and **block bitmap** in group 0, both marked `FIXED`.
  - Ends with `FILE SYSTEM WAS MODIFIED` and `Exit status is 1`.
- **Dependencies**: `e2fsck` behavior/output format, test harness prompt handling (answering `yes`), and the corrupted test image.
- **Integration role**: Verifies repair path under `metadata_csum` corruption, including both descriptor and bitmap checksum repair plus non-zero exit-on-modification semantics.
- **Risks**: Output-string brittleness (wording, punctuation, pass ordering, hex formatting) across e2fsprogs versions/locales can cause false test failures.
- **Study notes**: Compare with harness logic to confirm whether matching is strict/full-text and whether interactive prompt text is normalized.

### FILE: `sources/base-system/e2fsprogs/tests/f_bad_bmap_csum/expect.2`
- **Purpose**: Golden expected output for a follow-up `e2fsck` run after repairs.
- **Important symbols/config**:
  - Runs clean through Pass 1–5 with no repair messages.
  - Same filesystem usage summary (`11/128 files`, `18/512 blocks`).
  - `Exit status is 0` indicates clean filesystem after prior fix.
- **Dependencies**: Requires prior successful mutation of the image by first run (or use of a post-fix image snapshot if harness stages that way).
- **Integration role**: Confirms idempotence and post-repair cleanliness; ensures first-pass fixes are complete.
- **Risks**: If preceding step is skipped or image reset behavior changes, this expectation can fail despite correct checker logic.
- **Study notes**: Validate test sequencing/state management (same image reused vs copied between steps).

### FILE: `sources/base-system/e2fsprogs/tests/f_bad_bmap_csum/image.gz`
- **Purpose**: Compressed filesystem fixture used to trigger checksum-corruption paths.
- **Important symbols/config**: Binary gzip payload; exact on-disk metadata layout is part of test contract.
- **Dependencies**: Decompression tooling (`gzip`/harness), `e2fsck` parser/checker for ext metadata checksums.
- **Integration role**: Source artifact that reproduces the corruption scenario validated by `expect.1` and cleanup verified by `expect.2`.
- **Risks**: Binary fixture is opaque in review, easy to accidentally replace/regenerate with subtle behavioral drift; corruption pattern is not self-documenting.
- **Study notes**: For deeper understanding, decompress and inspect with ext tools (`dumpe2fs`, `debugfs`, `e2fsck -fn`) to map which metadata fields are intentionally bad.

### FILE: `sources/base-system/e2fsprogs/tests/f_bad_bmap_csum/name`
- **Purpose**: Human-readable test label.
- **Important symbols/config**: `"bad block/inode bitmap csum (metadata_csum)"` identifies target feature and fault class.
- **Dependencies**: Test harness metadata/indexing conventions for displaying/selecting tests by name.
- **Integration role**: Documentation/identification glue linking fixture and expected outputs to the `metadata_csum` checksum-validation domain.
- **Risks**: Minimal technical risk; potential ambiguity if naming diverges from actual corruption scope.
- **Study notes**: Keep name aligned with assertions in expect files (descriptor + bitmap checksum issues, not only bitmap).

