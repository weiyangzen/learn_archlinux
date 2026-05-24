# Research: sources/base-system/e2fsprogs/tests/f_ea_inode_self_ref/expect.1

Source group: `group-001673-7e39e28eb0b8`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/base-system/e2fsprogs/tests/f_ea_inode_self_ref/expect.1`

- **Purpose**: Golden output for the **first `e2fsck` run** on a deliberately corrupted test image (`self-referential ea_in_inode`).
- **Important symbols/config**:
  - `INLINE_DATA_FL` set on inode `16` but matching EA data missing.
  - Invalid EA payload: `value size (0)`.
  - Prompted repairs accepted (`Truncate? yes`, `Clear? yes`, `Fix? yes`).
  - `Exit status is 1` (fs errors found and fixed; filesystem modified).
- **Dependencies**:
  - Depends on `e2fsck` message text/stability and interactive-answer script behavior in the test harness.
  - Depends on the crafted image state in `image.gz`.
- **Integration role**:
  - Verifies that pass-1 metadata checks detect this specific EA corruption pattern and that repair path updates block bitmap/group summary.
- **Risks**:
  - Fragile against wording/output formatting changes in `e2fsck`.
  - Numeric deltas (e.g., `-20`) may shift if allocator/checker internals change.
- **Study notes**:
  - This file encodes expected **repair semantics**, not only detection.
  - Exit code transition is part of the contract (`1` before clean rerun).

---

### `sources/base-system/e2fsprogs/tests/f_ea_inode_self_ref/expect.2`

- **Purpose**: Golden output for the **second `e2fsck` run** after repairs from `expect.1`.
- **Important symbols/config**:
  - No corruption messages; only pass headers and final usage summary.
  - `Exit status is 0` indicates clean filesystem.
- **Dependencies**:
  - Relies on first run having applied fixes successfully.
  - Uses same image fixture, now expected to be consistent.
- **Integration role**:
  - Confirms idempotence/repair completeness: post-fix check must be clean.
- **Risks**:
  - Also sensitive to output formatting/text changes.
  - If first-pass fix behavior changes, this expected clean state may fail.
- **Study notes**:
  - Together with `expect.1`, this forms a two-phase regression: **detect+fix**, then **clean revalidation**.

---

### `sources/base-system/e2fsprogs/tests/f_ea_inode_self_ref/image.gz`

- **Purpose**: Compressed filesystem image fixture containing the targeted corruption scenario.
- **Important symbols/config**:
  - Binary gzip payload; structure is not readable in this excerpt.
  - Scenario inferred from neighboring files: self-referential `ea_in_inode` corruption involving inode `16`.
- **Dependencies**:
  - Consumed by the e2fsprogs test harness and `e2fsck`.
  - Coupled to expected outputs in `expect.1`/`expect.2`.
- **Integration role**:
  - Source artifact that drives deterministic checker behavior for this regression test.
- **Risks**:
  - Opaque binary fixture is hard to review/maintain.
  - Reproducibility depends on stable decompression and image layout assumptions.
- **Study notes**:
  - For deeper study, inspect decompressed filesystem metadata (inode flags, EA inode refs) rather than raw compressed bytes.

---

### `sources/base-system/e2fsprogs/tests/f_ea_inode_self_ref/name`

- **Purpose**: Human-readable test title/descriptor.
- **Important symbols/config**:
  - Text: `corrupted, self-referential ea_in_inode`.
- **Dependencies**:
  - Likely consumed by test listing/reporting scripts in the suite.
- **Integration role**:
  - Documents intent of fixture and expected behavior at a glance.
- **Risks**:
  - Minimal technical risk; mismatch risk if descriptor drifts from actual fixture behavior.
- **Study notes**:
  - Useful anchor when mapping failing CI output back to corruption class (EA-in-inode self-reference).

