# Research: sources/base-system/e2fsprogs/tests/f_clear_xattr/expect.1

Source group: `group-001634-cb358cbd2d98`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/base-system/e2fsprogs/tests/f_clear_xattr/expect.1`
- **Purpose**: Golden output for the **first** `e2fsck` pass on a deliberately inconsistent test image. It verifies that `e2fsck` detects and repairs stale ACL metadata when the `ext_attr` feature is absent.
- **Important symbols / configuration in output**:
  - `i_blocks` corrections on inodes `12–15`.
  - `i_file_acl ... should be zero` for `/dir`, `/file`, `/symlink`, `/long-symlink`.
  - Block bitmap fix `-(22--23)` and free-block recount updates.
  - Terminal markers: `FILE SYSTEM WAS MODIFIED` and `Exit status is 1` (repair-required run).
- **Dependencies**:
  - Compared by test harness (`tests/run_e2fsck`) against filtered `e2fsck` stdout/stderr.
  - Implicit dependency on stable `e2fsck` diagnostic phrasing after `filter.sed` normalization.
- **Integration role**: Encodes expected repair behavior and first-run exit semantics for regression detection.
- **Risks**:
  - Brittle to output text changes, inode numbering changes, or allocator/layout drift.
  - Any change in fix ordering/messages can fail test despite equivalent functional repair.
- **Study notes**:
  - This file shows the exact corruption model: orphaned `i_file_acl` block references (22/23) plus inconsistent block accounting.
  - Useful baseline when auditing ext2/ext3 compatibility paths around xattr cleanup logic.

### `sources/base-system/e2fsprogs/tests/f_clear_xattr/expect.2`
- **Purpose**: Golden output for the **second** `e2fsck` pass, validating post-repair cleanliness.
- **Important symbols / configuration in output**:
  - No corrections in Passes 1–5.
  - `Exit status is 0` indicates filesystem is now clean.
- **Dependencies**:
  - Same harness flow as `expect.1`; this is the idempotence check after first-pass fixes.
- **Integration role**: Confirms repair completeness and no residual inconsistencies.
- **Risks**:
  - Sensitive to summary/stat formatting changes (`files`, `blocks`) and exit-code policy changes.
- **Study notes**:
  - Pairing `expect.1` + `expect.2` is the core two-phase regression pattern in `e2fsprogs/tests`.

### `sources/base-system/e2fsprogs/tests/f_clear_xattr/image.gz`
- **Purpose**: Compressed filesystem fixture that reproduces the `i_file_acl` inconsistency scenario.
- **Important symbols / configuration**:
  - Gzip payload expands to `102400` bytes.
  - Payload type is `Linux rev 1.0 ext2 filesystem` (verified via `file` on decompressed stream).
- **Dependencies**:
  - Consumed by `run_e2fsck` (gunzipped to temp image before running `e2fsck`).
- **Integration role**: Deterministic repro artifact that drives both expected logs.
- **Risks**:
  - Binary fixture opacity: hard to review diffs semantically.
  - Regeneration with different mkfs/e2fsck versions may alter inode/block layout and break expectations.
- **Study notes**:
  - The tiny compressed size vs uncompressed size suggests highly sparse/repetitive image content, typical for compact regression fixtures.

### `sources/base-system/e2fsprogs/tests/f_clear_xattr/name`
- **Purpose**: Human-readable test description: `clearing i_file_acl when !ext_attr feature`.
- **Important symbols / configuration**:
  - Encodes the behavioral target (`i_file_acl` cleanup under no-`ext_attr` feature condition).
- **Dependencies**:
  - Read by test runner/reporting (`test_one`/`run_e2fsck` flow) for descriptive output.
- **Integration role**: Labels the regression intent in test listings and failure reports.
- **Risks**:
  - Minimal technical risk; main risk is ambiguity if wording drifts from actual fixture behavior.
- **Study notes**:
  - Keep this description aligned with expected outputs if fixture scope expands beyond `i_file_acl` cleanup.

