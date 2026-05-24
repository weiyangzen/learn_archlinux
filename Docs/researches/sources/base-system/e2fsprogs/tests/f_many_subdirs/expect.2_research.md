# Research: sources/base-system/e2fsprogs/tests/f_many_subdirs/expect.2

Source group: `group-001747-72dda7d33d38`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/base-system/e2fsprogs/tests/f_many_subdirs/expect.1`
- **Purpose**: Golden output for the **first `e2fsck` run** on a crafted filesystem with extreme subdirectory counts and multiple intentional inconsistencies.
- **Important symbols/config**:
  - `Pass 1..5` structure matches `e2fsck` phase flow.
  - Explicit repair prompts and `yes` answers (e.g., inode dtime, ref counts, bitmaps, group summaries).
  - Key edge signal: `Directory exceeds max links, but no DIR_NLINK feature in superblock. Fix? yes`.
  - Terminal state: `FILE SYSTEM WAS MODIFIED`, `Exit status is 1`.
- **Dependencies**:
  - Depends on stable `e2fsck` diagnostic text and pass ordering.
  - Depends on test image contents producing exact inode/group/accounting deltas.
  - Likely depends on harness feeding affirmative responses.
- **Integration role**:
  - Validates detection + repair behavior for high-link-count directory scenarios and overflow/underflow refcount conditions.
  - Serves as regression guard for DIR_NLINK-related handling and metadata reconciliation.
- **Risks**:
  - Brittle against wording/format changes in `e2fsck` output.
  - Locale or version differences can cause false failures.
  - Exact inode/group numbers make test sensitive to fixture generation changes.
- **Study notes**:
  - Shows two-step test design: first run must modify FS and return nonzero.
  - Captures both semantic fixes (refcounts/link model) and accounting fixes (bitmaps/group summaries).

### `sources/base-system/e2fsprogs/tests/f_many_subdirs/expect.2`
- **Purpose**: Golden output for the **second `e2fsck` run** after repairs; verifies filesystem is now clean.
- **Important symbols/config**:
  - Same `Pass 1..5` progression but no repair prompts.
  - Clean end state with `Exit status is 0`.
- **Dependencies**:
  - Depends on first-pass repairs being complete and deterministic.
  - Depends on stable summary formatting from `e2fsck`.
- **Integration role**:
  - Confirms idempotence: after first repair pass, subsequent check should not mutate metadata.
  - Pairs with `expect.1` to validate full repair lifecycle.
- **Risks**:
  - Any upstream message formatting drift can break match.
  - If first phase fixture or fix logic changes, this file may desync from `expect.1`.
- **Study notes**:
  - Critical invariant: repaired FS remains consistent across reruns.
  - Nonzero->zero status transition is the core behavioral assertion.

### `sources/base-system/e2fsprogs/tests/f_many_subdirs/name`
- **Purpose**: Human-readable test label: `directory with more than 65000 sub-directories`.
- **Important symbols/config**:
  - Encodes scenario intent (very high subdirectory/link-count boundary).
- **Dependencies**:
  - Consumed by test listing/reporting infrastructure (naming/selection UX), not runtime FS logic.
- **Integration role**:
  - Documents the edge case covered by `f_many_subdirs`, improving discoverability in suite output.
- **Risks**:
  - Minimal technical risk; mismatch risk is mostly documentation clarity if behavior evolves.
- **Study notes**:
  - Aligns directly with DIR_NLINK boundary behavior tested in `expect.1`/`expect.2`.

