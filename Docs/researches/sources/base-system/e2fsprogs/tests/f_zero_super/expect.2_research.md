# Research: sources/base-system/e2fsprogs/tests/f_zero_super/expect.2

Source group: `group-001822-0b2ed5e189d9`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/base-system/e2fsprogs/tests/f_zero_super/expect.1`

- **Purpose**: Golden output for the **first** `e2fsck` pass on a corrupted ext filesystem image (damaged primary superblock path).
- **Important symbols/configuration**:
  - Contains expected diagnostic sequence: bad superblock magic, fallback to backup superblocks, 5 fsck passes.
  - Expects interactive fixes to be auto-answered (`Fix? yes`), consistent with harness default `FSCK_OPT=-yf`.
  - Final lines encode required outcome: filesystem modified and `Exit status is 1`.
- **Dependencies**:
  - Compared by `tests/run_e2fsck` (`cmp`/`diff`) after output normalization via `tests/filter.sed`.
  - Produced by `e2fsck` invoked as `$FSCK $FSCK_OPT -N test_filesys $TMPFILE`.
- **Integration role**: Validates recovery behavior when the primary superblock is invalid and metadata counters must be repaired.
- **Risks**:
  - Brittle against wording/order changes in `e2fsck` output.
  - Exit status semantics must remain stable (`1` == corrected errors).
  - Any localization/noise not removed by filter can cause false failures.
- **Study notes**:
  - This file captures the “repair happened” phase.
  - Counter mismatches (free blocks/inodes) are key assertions, not incidental logs.

## FILE: `sources/base-system/e2fsprogs/tests/f_zero_super/expect.2`

- **Purpose**: Golden output for the **second** `e2fsck` pass on the same image after first-pass repairs.
- **Important symbols/configuration**:
  - Shows only normal 5-pass check and summary, with no repair prompts.
  - Requires `Exit status is 0` (clean filesystem).
- **Dependencies**:
  - Used by `run_e2fsck` as `EXP2`; second run uses `SECOND_FSCK_OPT=-yf` by default.
- **Integration role**: Proves idempotence and post-repair cleanliness (no remaining inconsistencies).
- **Risks**:
  - Same output-fragility risk as `expect.1`.
  - If first-pass behavior changes, this file may fail indirectly.
- **Study notes**:
  - Together with `expect.1`, this forms a two-phase contract: “repair then clean recheck.”

## FILE: `sources/base-system/e2fsprogs/tests/f_zero_super/image.gz`

- **Purpose**: Compressed fixture filesystem image that triggers the damaged-superblock recovery path.
- **Important symbols/configuration**:
  - Gzip artifact; `file` reports original size `12,288,000` bytes.
  - Harness default expects `image.gz` and decompresses to `$TMPFILE` before fsck.
- **Dependencies**:
  - Consumed by `run_e2fsck` via `gunzip < $IMAGE > $TMPFILE`.
  - Semantic expectations encoded externally in `expect.1`/`expect.2`.
- **Integration role**: Input corpus for regression of superblock fallback and counter-fix logic.
- **Risks**:
  - Binary fixture is opaque in text review; corruption or accidental replacement is hard to detect without runtime checks.
  - Compression metadata/format changes are usually harmless, content changes are not.
- **Study notes**:
  - Treat as canonical test vector; update only with regenerated expectations and explicit rationale.

## FILE: `sources/base-system/e2fsprogs/tests/f_zero_super/name`

- **Purpose**: Human-readable test description shown by harness output.
- **Important symbols/configuration**:
  - Value: `fallback for damaged superblock`.
- **Dependencies**:
  - Read by `tests/test_one.in` (`test_description`) and included in pass/fail reporting.
- **Integration role**: Improves diagnosability of suite results; no execution logic.
- **Risks**:
  - Minimal technical risk; stale/unclear wording can mislead triage.
- **Study notes**:
  - Keep aligned with what `expect.1` actually asserts: fallback to backup superblocks plus repair.

