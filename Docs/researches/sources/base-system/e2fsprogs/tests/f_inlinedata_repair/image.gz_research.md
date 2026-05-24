# Research: sources/base-system/e2fsprogs/tests/f_inlinedata_repair/image.gz

Source group: `group-001729-b1a10690140f`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/base-system/e2fsprogs/tests/f_inlinedata_repair/expect.1`

- **Purpose**: Golden output for the **first `e2fsck` pass** on a deliberately corrupted filesystem image; confirms repair prompts/actions for inline-data corruption and related metadata damage.
- **Important symbols/configuration**:
  - 5-pass `e2fsck` flow is visible (`Pass 1`..`Pass 5`).
  - Inline-data-specific check: `INLINE_DATA_FL` set but missing xattr.
  - Multiple forced fixes (`Fix? yes`, `Clear? yes`, `Salvage? yes`) indicate test likely runs with auto-yes behavior.
  - Expected terminal state: `FILE SYSTEM WAS MODIFIED` and `Exit status is 1`.
- **Dependencies**:
  - Depends on `e2fsck` message formats and repair logic.
  - Tightly coupled to inode/block numbering and corruption pattern in `image.gz`.
- **Integration role**:
  - Acts as an assertion artifact for phase-1 repair behavior in the test harness.
  - Validates that corruption is detected and repaired, not merely reported.
- **Risks**:
  - Brittle against upstream wording/punctuation changes in `e2fsck` diagnostics.
  - Inode-number-specific expectations can fail if fixture generation changes.
- **Study notes**:
  - Useful for mapping which corruption classes this test covers: inline data/xattr mismatch, bad file types/modes, directory entry salvage, invalid symlinks, unattached zero-length inode cleanup.

---

### `sources/base-system/e2fsprogs/tests/f_inlinedata_repair/expect.2`

- **Purpose**: Golden output for a **follow-up `e2fsck` run** after repairs; verifies clean filesystem state.
- **Important symbols/configuration**:
  - Same 5-pass traversal, but no repair prompts/errors.
  - Expected terminal state: no “modified” banner, `Exit status is 0`.
- **Dependencies**:
  - Depends on repaired image state produced by prior run matching `expect.1`.
  - Depends on stable summary counters (`26/128 files`, `18/512 blocks`).
- **Integration role**:
  - Confirms repair idempotency/completeness: second check should be clean.
- **Risks**:
  - Summary counters may change if fixture or fsck behavior changes, causing false failures.
- **Study notes**:
  - Paired with `expect.1` to model “repair then verify clean” lifecycle.

---

### `sources/base-system/e2fsprogs/tests/f_inlinedata_repair/image.gz`

- **Purpose**: Compressed binary fixture containing the corrupted filesystem image used by this test.
- **Important symbols/configuration**:
  - Gzip-compressed payload; internal filesystem structure is not readable from this text dump.
- **Dependencies**:
  - Consumed by test setup/tools that decompress and run `e2fsck` against it.
- **Integration role**:
  - Source-of-truth corruption corpus that drives inode/mode/dir/symlink failures seen in `expect.1`.
- **Risks**:
  - Binary fixture opacity makes review difficult; accidental regeneration can silently alter expected inode layout.
  - Compression/container changes can break harness assumptions if not updated consistently.
- **Study notes**:
  - If deeper analysis is needed, decompress and inspect with ext* tooling (`debugfs`, `dumpe2fs`) to map exact crafted corruption to expected messages.

---

### `sources/base-system/e2fsprogs/tests/f_inlinedata_repair/name`

- **Purpose**: Human-readable test descriptor: “repair corrupt inline data files”.
- **Important symbols/configuration**:
  - Single-line metadata label; no executable logic.
- **Dependencies**:
  - Used by test harness/reporting conventions in e2fsprogs test suite.
- **Integration role**:
  - Improves test discoverability and output readability.
- **Risks**:
  - Low technical risk; only naming clarity/consistency concerns.
- **Study notes**:
  - Name aligns with the two-stage expectations and confirms test intent centers on inline-data repair path.

