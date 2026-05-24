# Research: sources/base-system/e2fsprogs/tests/f_quota_shrinkdir/expect.2

Source group: `group-001776-6da5fd31ed37`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/base-system/e2fsprogs/tests/f_quota_shrinkdir/expect.1`
- **Purpose:** Golden output for the first `e2fsck` pass on this corrupted quota+directory fixture; verifies that fixes are applied.
- **Important symbols/configuration:** `Pass 3A: Optimizing directories`, `/lost+found not found. Create? yes`, two `[QUOTA WARNING]` lines for `ID 0`, and prompts to update quota types `0` and `1`.
- **Dependencies:** Coupled to `run_e2fsck` behavior (`FSCK_OPT=-yf` by default), `e2fsck` output format, and test output normalization via `filter.sed`.
- **Integration role:** Compared against generated `*.1.log`; expected to end with `FILE SYSTEM WAS MODIFIED` and `Exit status is 1` (repair happened).
- **Risks:** Very output-text-sensitive; wording/order changes in newer `e2fsck` can cause false failures. Also sensitive to feature behavior around directory optimization and quota repair.
- **Study notes:** This case specifically asserts quota recalculation after directory optimization and `lost+found` creation, not just generic quota mismatch repair.

## FILE: `sources/base-system/e2fsprogs/tests/f_quota_shrinkdir/expect.2`
- **Purpose:** Golden output for the second `e2fsck` pass after first-pass repairs.
- **Important symbols/configuration:** No warnings/prompts; ends with `Exit status is 0`.
- **Dependencies:** Same harness path as pass 1 (`run_e2fsck` second invocation using `SECOND_FSCK_OPT=-yf` unless overridden).
- **Integration role:** Verifies idempotence/clean-state invariant: once repaired, rerun must be clean.
- **Risks:** Any residual non-determinism in repair logic will show here as a regression (unexpected warnings or non-zero exit).
- **Study notes:** Mirrors standard e2fsprogs regression contract from tests README: first pass fixes (`1`), second pass clean (`0`).

## FILE: `sources/base-system/e2fsprogs/tests/f_quota_shrinkdir/image.gz`
- **Purpose:** Compressed filesystem fixture that triggers the shrinkdir/quota inconsistency scenario.
- **Important symbols/configuration:** Gzip member name `image`; uncompressed size `8,388,608` bytes (from `gzip -l`), consumed as default `$test_dir/image.gz`.
- **Dependencies:** `gunzip` in harness (`run_e2fsck`) and `e2fsck` parser/repair logic for ext* metadata including quota accounting.
- **Integration role:** Primary test input; decompressed to temp image, then scanned/fixed twice by `e2fsck`, with outputs matched to `expect.1`/`expect.2`.
- **Risks:** Binary fixture opacity makes intent harder to audit; any accidental regeneration can silently change semantics while keeping similar log shape.
- **Study notes:** Best understood together with sibling quota fixtures (`f_quota_extent_opt`, `f_quota_deallocate_inode`) that validate other quota-update trigger paths.

## FILE: `sources/base-system/e2fsprogs/tests/f_quota_shrinkdir/name`
- **Purpose:** Human-readable one-line test description shown by the test harness.
- **Important symbols/configuration:** Text: `update quota on directory optimization`.
- **Dependencies:** Read by harness/test reporting conventions for labeling pass/fail output.
- **Integration role:** Documents the regression target and helps triage failures quickly in batch runs.
- **Risks:** If description drifts from fixture behavior, maintainers may misdiagnose failures.
- **Study notes:** The name aligns tightly with `expect.1` evidence (`Pass 3A` + quota warning updates), so this is a focused regression case rather than a broad quota test.

