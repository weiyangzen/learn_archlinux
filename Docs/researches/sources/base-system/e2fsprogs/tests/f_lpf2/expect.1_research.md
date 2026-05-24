# Research: sources/base-system/e2fsprogs/tests/f_lpf2/expect.1

Source group: `group-001745-eb0cfa05e91f`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE: `sources/base-system/e2fsprogs/tests/f_lpf2/expect.1`

- **Purpose:** Golden output for the first `e2fsck` pass on a corrupted fixture FS; documents that repairs are applied.
- **Important symbols/configuration:** Contains deterministic fsck prompts/results: reconnect unlinked directories (`inode 12`, `inode 13`) to `/lost+found`, create `/lost+found`, fix refcounts (`inode 2/12/13`), fix block bitmap delta (`-(9--19)`), and group/global free inode/block/dir counters. Final status is `Exit status is 1` (errors found and fixed).
- **Dependencies:** Compared by test harness (`run_e2fsck`) against filtered fsck stdout/stderr (`filter.sed`), with default fsck flags `-yf`.
- **Integration role:** Defines expected mutation behavior for pass 1 in regression testing; if fsck behavior changes, this file drives pass/fail.
- **Risks:** Highly brittle to wording/order changes in `e2fsck` output, prompt policy changes, localization, or metadata accounting differences across versions/features.
- **Study notes:** Confirms this case is specifically about lost-directory recovery plus accounting reconciliation, not just one isolated inode fix.

### FILE: `sources/base-system/e2fsprogs/tests/f_lpf2/expect.2`

- **Purpose:** Golden output for second `e2fsck` pass after repairs, asserting filesystem is now clean.
- **Important symbols/configuration:** Shows all five fsck passes with no corrective prompts; final `Exit status is 0`.
- **Dependencies:** Same harness path as `expect.1`; compared to second run output (`OUT2` vs `EXP2`).
- **Integration role:** Idempotence check: first pass may modify; second pass must not require further fixes.
- **Risks:** Same output-fragility risk; also catches subtle regressions where first-pass fixes are incomplete.
- **Study notes:** The `1 -> 0` exit-code transition is core to this test family’s contract.

### FILE: `sources/base-system/e2fsprogs/tests/f_lpf2/image.gz`

- **Purpose:** Compressed corrupted filesystem fixture used as test input.
- **Important symbols/configuration:** Gzip payload named `image`; compressed size `450` bytes, uncompressed `102400` bytes; decompresses to an **ext2 rev 1.0** filesystem image (UUID present).
- **Dependencies:** Consumed by `run_e2fsck` (`IMAGE=$test_dir/image.gz` by default), decompressed into `$TMPFILE`, then checked/fixed by the configured fsck binary.
- **Integration role:** Ground-truth artifact that triggers the exact lost+found/relink/refcount/bitmap scenario captured by `expect.1` and `expect.2`.
- **Risks:** Binary fixtures are opaque in diffs and easy to desynchronize from expectations; regeneration must be tightly controlled to avoid accidental semantic drift.
- **Study notes:** Small, highly compressible image indicates intentionally minimal crafted corruption case for fast regression execution.

### FILE: `sources/base-system/e2fsprogs/tests/f_lpf2/name`

- **Purpose:** Human-readable one-line test description.
- **Important symbols/configuration:** Text: `create lost+found and reconnect lost directory`.
- **Dependencies:** Used by test orchestration/reporting conventions in this test suite (description metadata alongside image/expect files).
- **Integration role:** Encodes testcase intent for maintainers and test output readability.
- **Risks:** If description drifts from fixture semantics, debugging and triage become slower.
- **Study notes:** Matches the concrete actions in `expect.1` (lost+found creation + reconnect of unconnected directories).

