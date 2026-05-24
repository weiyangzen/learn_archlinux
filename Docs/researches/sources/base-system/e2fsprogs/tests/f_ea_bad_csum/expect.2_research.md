# Research: sources/base-system/e2fsprogs/tests/f_ea_bad_csum/expect.2

Source group: `group-001666-f7f4f9440953`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE: `sources/base-system/e2fsprogs/tests/f_ea_bad_csum/expect.1`

- **Purpose**: Golden output for the **first** `e2fsck` pass on a deliberately corrupted filesystem image. Confirms detection and repair of bad extended-attribute (EA) metadata/checksums.
- **Important symbols/configuration**:
  - `Pass 1..5` flow indicates full fsck lifecycle.
  - Key corruption markers:
    - `Inode 12 has a bad extended attribute block 1074`
    - `Inode 13 ... hash (...) is invalid`
    - `Inode 14 extended attribute block 1076 ... checksum does not match`
  - Repair confirmations: multiple `Fix? yes` / `Clear? yes`.
  - `Exit status is 1` (errors found and corrected).
  - Post-fix accounting deltas: block bitmap and free-block count corrections.
- **Dependencies**:
  - Exact phrasing depends on `e2fsck` diagnostic strings and test output filtering.
  - Compared by the e2fsprogs test harness against runtime output.
- **Integration role**:
  - Primary regression oracle: verifies EA checksum corruption is both detected and auto-repaired on first run.
- **Risks**:
  - Brittle to message wording/order changes across `e2fsck` versions.
  - Numeric details (inode/block IDs, counts) tightly couple to the exact test image layout.
- **Study notes**:
  - This file captures three EA-related failure classes in one fixture: bad EA block, invalid EA hash, checksum mismatch.

---

### FILE: `sources/base-system/e2fsprogs/tests/f_ea_bad_csum/expect.2`

- **Purpose**: Golden output for the **second** `e2fsck` pass after first-pass repairs.
- **Important symbols/configuration**:
  - Clean `Pass 1..5` with no repair prompts.
  - `Exit status is 0` (no remaining errors).
- **Dependencies**:
  - Depends on first-pass behavior having fully repaired metadata.
- **Integration role**:
  - Confirms idempotent recovery: after repairs, filesystem re-check is clean.
- **Risks**:
  - Any partial-repair regression will surface here as extra diagnostics or non-zero exit.
- **Study notes**:
  - Together with `expect.1`, this enforces the standard two-pass fsck regression contract: `1` then `0`.

---

### FILE: `sources/base-system/e2fsprogs/tests/f_ea_bad_csum/image.gz`

- **Purpose**: Compressed corrupted filesystem fixture used as test input.
- **Important symbols/configuration**:
  - Gzip payload; observed uncompressed size is `2,097,152` bytes (2 MiB).
  - Filename and paired expectations indicate corruption targets EA metadata checksum handling (`metadata_csum` context from `name` file).
- **Dependencies**:
  - Requires decompression (`gunzip`) by test harness before `e2fsck` runs.
  - Runtime behavior depends on ext filesystem parsing and checksum logic in `e2fsck`.
- **Integration role**:
  - Ground-truth artifact that triggers the exact inode/block diagnostics asserted by `expect.1`/`expect.2`.
- **Risks**:
  - Binary fixture is opaque in review diffs; corruption intent is not self-describing without paired text files.
  - Replacing/regenerating image can invalidate many expected numeric details.
- **Study notes**:
  - Treat as immutable regression seed unless intentionally updating expectations and validating both passes.

---

### FILE: `sources/base-system/e2fsprogs/tests/f_ea_bad_csum/name`

- **Purpose**: Human-readable test description shown by harness: `EA block with bad checksum (metadata_csum)`.
- **Important symbols/configuration**:
  - Encodes the feature/failure focus in one line: EA block checksum under metadata checksum feature set.
- **Dependencies**:
  - Consumed by test runner for reporting labels.
- **Integration role**:
  - Improves traceability in suite output; maps fixture directory to intent.
- **Risks**:
  - If description drifts from actual fixture behavior, debugging triage gets misleading labels.
- **Study notes**:
  - Description aligns with `expect.1` diagnostics (bad EA block/hash/checksum paths).

