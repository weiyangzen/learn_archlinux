# Research: sources/base-system/e2fsprogs/tests/f_badinode/expect.1

Source group: `group-001614-5a48244b0b76`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/base-system/e2fsprogs/tests/f_badinode/expect.1`

- **Purpose**
  - Golden output for the **first `e2fsck` pass** on a deliberately corrupted ext2 test image.
  - Encodes expected detection + repair prompts/results for bad inode metadata and special-file/symlink inconsistencies.

- **Important symbols/configuration**
  - `Pass 1..5` lines map to `e2fsck` check phases.
  - `Fix? yes` / `Clear? yes` indicates this test expects auto-fix behavior (runner default uses `-yf`).
  - Final `Exit status is 1` is critical: first pass should report “errors found and corrected.”

- **Dependencies**
  - Consumed by `tests/run_e2fsck` as `EXP1` (or decompressed equivalent if `.gz`).
  - Compared via `cmp`/`diff` after `filter.sed` normalization.
  - Depends on deterministic filtered output formatting from `e2fsck`.

- **Integration role**
  - Regression lock for repair behavior on corrupted inode fields (`i_blocks`, `i_file_acl`, `i_blocks_hi`, invalid mode/device/symlink, bitmap/free-block corrections).

- **Risks**
  - Fragile against wording/order changes in `e2fsck` diagnostics.
  - Locale variance would break matching (runner forces `LC_ALL=C`, mitigating this).
  - If filter rules miss new volatile lines, test can fail spuriously.

- **Study notes**
  - This file demonstrates expected “dirty -> repaired” transition and which inode anomalies are explicitly covered.

---

## FILE: `sources/base-system/e2fsprogs/tests/f_badinode/expect.2`

- **Purpose**
  - Golden output for the **second `e2fsck` pass** on the same image after first-pass repair.

- **Important symbols/configuration**
  - Only pass headers + summary remain; no repair prompts.
  - `Exit status is 0` verifies filesystem is clean after first pass.

- **Dependencies**
  - Consumed by `run_e2fsck` as `EXP2`.
  - Same normalization path through `filter.sed`.

- **Integration role**
  - Confirms idempotence/stability: once repaired, re-check should be clean.

- **Risks**
  - Any new non-filtered informational output can invalidate strict byte-compare.
  - If first pass behavior changes, this second-pass baseline may become inconsistent.

- **Study notes**
  - Together with `expect.1`, this encodes the core two-pass contract described in `tests/README` (first run fixes, second run clean).

---

## FILE: `sources/base-system/e2fsprogs/tests/f_badinode/image.gz`

- **Purpose**
  - Compressed test fixture containing the corrupted filesystem under test.

- **Important symbols/configuration**
  - Gzip payload expands to ~100 KiB ext2 image (`original size 102400`).
  - Detected UUID is all zeros before repair, matching `expect.1` line about generating UUID.

- **Dependencies**
  - Decompressed by `run_e2fsck` (`gunzip < $IMAGE > $TMPFILE`) unless overridden.
  - Fed directly to `$FSCK` test binary invocation.

- **Integration role**
  - Source of truth for corruption scenarios validated by `expect.1`/`expect.2`.

- **Risks**
  - Binary fixture is opaque in text review; corruption intent is inferred from outputs, not self-describing.
  - Regenerating fixture without synchronized expected logs will break regression.
  - Compression metadata/timestamps are irrelevant to semantics but can confuse provenance tracking.

- **Study notes**
  - For deeper analysis, mount/debug with `debugfs`/`dumpe2fs` or inspect image-generation history (none present in this folder).

---

## FILE: `sources/base-system/e2fsprogs/tests/f_badinode/name`

- **Purpose**
  - Human-readable test description string: `corrupted inode entries`.

- **Important symbols/configuration**
  - Loaded by `tests/test_one.in` as `test_description` when present.

- **Dependencies**
  - Used only for reporting (`<test_name>: <test_description>: ok/failed/skipped`), not logic.

- **Integration role**
  - Improves test log readability and triage context in suite runs.

- **Risks**
  - Minimal; stale or vague wording can reduce diagnostic clarity.

- **Study notes**
  - This directory has no local `script`; execution falls back to `defaults/f_script`, which sources `run_e2fsck`.

