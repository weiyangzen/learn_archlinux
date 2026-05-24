# Research: sources/base-system/e2fsprogs/tests/f_reconnect/expect.2

Source group: `group-001780-809c3f53416a`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE: `sources/base-system/e2fsprogs/tests/f_reconnect/expect.1`

- **Purpose**: Golden output for the **first** `e2fsck` pass in this regression case, where corruption is expected and repaired.
- **Important symbols/configuration**:
  - Pass sequence `1..5` confirms full fsck flow.
  - Three orphaned inodes (`12`, `13`, `14`) are reconnected to `/lost+found`.
  - Each inode shows refcount correction (`2 -> 1`) with interactive-style “Fix? yes”.
  - Terminal markers: `***** FILE SYSTEM WAS MODIFIED *****` and `Exit status is 1`.
- **Dependencies**:
  - Compared by the test harness (`run_e2fsck`) against first-run log after `filter.sed` normalization.
  - Relies on `e2fsck` behavior and message wording.
- **Integration role**: Encodes expected “repair happened” behavior; failing match means reconnect/refcount repair flow or output contract changed.
- **Risks**:
  - Text-output brittleness across `e2fsck` versions/prompt wording.
  - Any change in inode numbering/layout in the seed image breaks this fixture.
- **Study notes**: Treat as behavioral spec for “disconnected inode reconnect + refcount fix” in one run.

---

### FILE: `sources/base-system/e2fsprogs/tests/f_reconnect/expect.2`

- **Purpose**: Golden output for the **second** `e2fsck` pass, validating post-repair cleanliness.
- **Important symbols/configuration**:
  - Same pass structure, but no repair prompts/messages.
  - No “FILE SYSTEM WAS MODIFIED” line.
  - Ends with `Exit status is 0` (clean filesystem).
- **Dependencies**:
  - Compared by harness as second-run log (`OUT2` vs `EXP2`).
- **Integration role**: Confirms idempotence: after first repair, immediate re-run should be clean.
- **Risks**:
  - Sensitive to any residual metadata differences that cause nonzero second-run status.
  - Output-format drift can fail test even if logic is correct.
- **Study notes**: Pair this with `expect.1` to understand “repair then clean” two-phase regression pattern.

---

### FILE: `sources/base-system/e2fsprogs/tests/f_reconnect/image.gz`

- **Purpose**: Compressed seed filesystem image containing the reconnect/refcount defect scenario.
- **Important symbols/configuration**:
  - Gzip file; expands to `102400` bytes (100 KiB) filesystem test image.
  - `run_e2fsck` uses `IMAGE=$test_dir/image.gz` by default, then `gunzip` to temp file.
- **Dependencies**:
  - `gunzip/gzip` tooling in test flow.
  - `e2fsck` runtime behavior against this exact binary image.
- **Integration role**: Ground-truth input state; all expected logs depend on this binary fixture’s exact on-disk metadata.
- **Risks**:
  - Opaque binary artifact is hard to review/diff in code review.
  - Regeneration with different toolchain/options can silently shift inode layout and invalidate expectations.
- **Study notes**: If expectations fail unexpectedly, verify image provenance first before touching text fixtures.

---

### FILE: `sources/base-system/e2fsprogs/tests/f_reconnect/name`

- **Purpose**: Human-readable test description string (`simple disconnected file inode`).
- **Important symbols/configuration**:
  - Loaded by `tests/test_one.in` when `$test_dir/name` exists.
  - Used in status lines (`<test_name>: <description>: ok/failed/skipped`).
- **Dependencies**:
  - Shell harness (`test_one.in`) and reporting pipeline.
- **Integration role**: Metadata only; improves traceability in batch test output without affecting fsck mechanics.
- **Risks**:
  - Minimal technical risk; misleading text can confuse triage if it no longer matches fixture behavior.
- **Study notes**: Keep description aligned with actual corruption scenario represented by `image.gz` and `expect.*`.

