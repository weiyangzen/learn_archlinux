# Research: sources/base-system/e2fsprogs/tests/f_bad_bbitmap/expect.1

Source group: `group-001600-a002fd36cc75`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE: `sources/base-system/e2fsprogs/tests/f_bad_bbitmap/expect.1`

- **Purpose**
  - Golden output for the first `e2fsck` pass against a deliberately corrupted filesystem image.
  - Verifies interactive repair flow for block-group metadata checksum and block bitmap corruption.

- **Important symbols/configuration**
  - Prompts and decisions: `Fix? yes` appears for both descriptor checksum and bitmap differences.
  - Integrity detail: `Group descriptor 0 checksum is 0x49ff, should be 0x4972. FIXED.`
  - Corruption signature: `Block bitmap differences:  -(8--10) -(12--17) -(19--31)`
  - Expected mutation marker: `***** FILE SYSTEM WAS MODIFIED *****`
  - Expected exit code text: `Exit status is 1` (non-clean because fixes were applied).

- **Dependencies**
  - Depends on `e2fsck` output format and pass ordering (Pass 1..5).
  - Consumed by test harness diff/compare logic (string-level expectation).

- **Integration role**
  - Acts as phase-1 oracle in a two-step corruption test: repair run must match this transcript before phase-2 clean check.

- **Risks**
  - Highly brittle to wording/punctuation changes in `e2fsck` messages.
  - Numeric details (checksums, block ranges, counts) couple tightly to the exact test image bytes.

- **Study notes**
  - Treat this as behavioral contract for “repair happened” semantics: prompt -> fix lines -> modified banner -> exit 1.


### FILE: `sources/base-system/e2fsprogs/tests/f_bad_bbitmap/expect.2`

- **Purpose**
  - Golden output for second `e2fsck` pass after repairs, confirming filesystem is now consistent.

- **Important symbols/configuration**
  - Only pass progression and final usage summary remain.
  - No fix prompts, no “modified” banner.
  - Exit expectation: `Exit status is 0`.

- **Dependencies**
  - Same `e2fsck` pass text dependencies as `expect.1`, but for clean-state behavior.

- **Integration role**
  - Validates repair persistence/idempotence: rerun should be clean and successful.

- **Risks**
  - Also format-sensitive; minor diagnostic text drift can fail test despite correct behavior.

- **Study notes**
  - Pair with `expect.1` as a before/after invariant: first run fixes, second run clean.


### FILE: `sources/base-system/e2fsprogs/tests/f_bad_bbitmap/image.gz`

- **Purpose**
  - Compressed test disk image containing crafted corruption used by this testcase.
  - Fixture source for reproducing checksum and block-bitmap inconsistencies.

- **Important symbols/configuration**
  - Gzip metadata indicates original uncompressed size `2097152` bytes (2 MiB).
  - Binary payload is not human-readable; behavior is inferred via expected fsck outputs.

- **Dependencies**
  - Requires decompression and test harness setup that runs `e2fsck` against resulting image.
  - Coupled with `expect.1`/`expect.2` expected transcripts.

- **Integration role**
  - Core input artifact driving deterministic fsck diagnostics for this scenario.

- **Risks**
  - Opaque binary fixture is hard to review; accidental regeneration/byte drift can silently change expected diagnostics.
  - Cross-version fsck behavior changes may require synchronized fixture and expectation updates.

- **Study notes**
  - If debugging failures, compare actual fsck transcript against both expects first; inspect image internals only if transcript divergence is unclear.


### FILE: `sources/base-system/e2fsprogs/tests/f_bad_bbitmap/name`

- **Purpose**
  - Human-readable test label: `corrupt block bitmap (metadata_csum)`.

- **Important symbols/configuration**
  - Encodes scenario focus: block bitmap corruption under metadata checksum feature context.

- **Dependencies**
  - Used by harness/reporting for test identification and readability.

- **Integration role**
  - Lightweight metadata tying this directory’s binary fixture and expected outputs to a named failure mode.

- **Risks**
  - Low technical risk; mostly documentation/reporting impact if mislabeled.

- **Study notes**
  - This label is a concise key for mapping the test to ext filesystem metadata checksum validation logic.

