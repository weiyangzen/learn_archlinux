# Research: sources/base-system/e2fsprogs/tests/f_inlinedir_detector/expect.2

Source group: `group-001731-ffb7850bed7e`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/base-system/e2fsprogs/tests/f_inlinedir_detector/expect.1`

- **Purpose:** Golden expected output for a first `e2fsck` run where corruption is detected and repaired.
- **Important symbols/configuration:**
  - Pass flow: `Pass 1` … `Pass 5` from `e2fsck`.
  - Specific repairs: inode `12` (special file flags/size), inode `13` (pipe vs directory), root entry `'moo'` filetype (`was 1, should be 5`).
  - Terminal status markers: `***** FILE SYSTEM WAS MODIFIED *****` and `Exit status is 1`.
- **Dependencies:** Highly coupled to exact `e2fsck` diagnostic text, inode numbering, and interactive auto-answer behavior (`Clear? yes`, `Fix? yes`).
- **Integration role:** Acts as a regression oracle that confirms inline-directory detection/repair triggers filesystem modification on first pass.
- **Risks:** Brittle against output wording changes, localization, or checker behavior drift; even minor text changes can fail test comparisons.
- **Study notes:** The `1 -> 5` filetype correction suggests dirent type mismatch repair is a key assertion in this test.

## `sources/base-system/e2fsprogs/tests/f_inlinedir_detector/expect.2`

- **Purpose:** Golden expected output for a follow-up `e2fsck` run after repairs, asserting a clean filesystem.
- **Important symbols/configuration:**
  - Same 5-pass structure, but no fix prompts.
  - Ends with `Exit status is 0` and no “filesystem modified” banner.
- **Dependencies:** Depends on deterministic post-repair state from the same fixture image and stable `e2fsck` output format.
- **Integration role:** Verifies idempotency: after one repair run, subsequent checks should be clean.
- **Risks:** Same text-fragility as `expect.1`; may break if status/report formatting changes.
- **Study notes:** `expect.1` + `expect.2` together encode a two-phase correctness model: detect/fix first, then clean recheck.

## `sources/base-system/e2fsprogs/tests/f_inlinedir_detector/image.gz`

- **Purpose:** Compressed ext2/ext4-style filesystem fixture used to trigger inline-dir detection behavior.
- **Important symbols/configuration (observed metadata):**
  - `gzip` file, compressed size `2640`, uncompressed size `2097152` bytes.
  - Decompressed `file` signature: `Linux rev 1.0 ext2 filesystem data` with features noted as `(extents) (64bit) (large files) (huge files)`.
  - gzip mtime: `Wed Jan 21 07:14:14 2015`.
  - SHA-256:
    - compressed: `06ad2c37baa7c7fa7c130736cb42e51a573df08269e01ed8cbed6013589cce1b`
    - uncompressed: `5772f949d747ce58f323eaa72dcc727c65b3d7b2f783bff98d4c05adcd3cb9a6`
- **Dependencies:** Consumed by test harness tooling that runs `e2fsck` against this image and compares output to `expect.*`.
- **Integration role:** Provides deterministic corrupted-start state needed to reproduce the exact inode/dirent issues asserted in expected outputs.
- **Risks:** Binary fixture opacity (hard to review semantically), potential platform/tool-version sensitivity, and silent fixture drift if regenerated.
- **Study notes:** Hashes are useful for provenance checks during repo-wide research and CI reproducibility audits.

## `sources/base-system/e2fsprogs/tests/f_inlinedir_detector/name`

- **Purpose:** Human-readable short description of the test case.
- **Important symbols/configuration:** Single line: `detect inline dirs correctly`.
- **Dependencies:** Likely consumed by test listing/reporting logic in the e2fsprogs test framework.
- **Integration role:** Labels the scenario for maintainers and test output readability.
- **Risks:** Minimal technical risk; only naming clarity/consistency concerns.
- **Study notes:** Confirms intent of the fixture pair: correctness of inline-directory detection and repair path.

