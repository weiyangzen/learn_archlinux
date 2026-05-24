# Research: sources/base-system/e2fsprogs/tests/f_dir_bad_mode/image.gz

Source group: `group-001652-c317eb40882e`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/base-system/e2fsprogs/tests/f_dir_bad_mode/expect.1`

- **Purpose**: Golden output for the first `e2fsck` pass on a deliberately corrupted filesystem image.
- **Important symbols/configuration**:
  - Detects inode-type mismatch: `Inode 12 is a socket but it looks like it is really a directory.`
  - Interactive repair prompt path is exercised via `Fix? yes` (the harness uses `-y`, so auto-yes behavior is expected).
  - Expected non-zero first-pass exit: `Exit status is 1`.
  - Expected mutation marker: `***** FILE SYSTEM WAS MODIFIED *****`.
- **Dependencies**:
  - Compared by `run_e2fsck` as `EXP1` against first-run filtered log (`OUT1`).
  - Output shape depends on `e2fsck` pass sequencing and `filter.sed` normalization.
- **Integration role**:
  - Verifies that `e2fsck` both detects and repairs bad `i_mode`/inode type metadata on first run.
- **Risks**:
  - Fragile against output wording/order changes across `e2fsck` versions or filter changes.
  - Exit code semantics must stay consistent (`1` meaning corrected errors).
- **Study notes**:
  - This file encodes the “repair happened” phase, not steady-state correctness.

### `sources/base-system/e2fsprogs/tests/f_dir_bad_mode/expect.2`

- **Purpose**: Golden output for the second `e2fsck` pass after first-pass repair.
- **Important symbols/configuration**:
  - No repair prompts or modification banner expected.
  - Expected clean exit: `Exit status is 0`.
  - Same pass structure and summary line retained.
- **Dependencies**:
  - Compared by `run_e2fsck` as `EXP2` against second-run filtered log (`OUT2`).
- **Integration role**:
  - Confirms idempotence: after repair, rerun is clean and stable.
- **Risks**:
  - Same textual brittleness as `expect.1`.
  - If first-pass fix behavior changes, this clean-state expectation may fail indirectly.
- **Study notes**:
  - Together with `expect.1`, this enforces a two-phase contract: “fix then clean.”

### `sources/base-system/e2fsprogs/tests/f_dir_bad_mode/image.gz`

- **Purpose**: Compressed seed filesystem image containing the crafted corruption for this regression.
- **Important symbols/configuration**:
  - Binary gzip artifact (`image` payload); test harness gunzips to a temp file before fsck.
  - Local inspection shows original size modulo `2^32` is `102400` bytes (consistent with tiny test fs).
- **Dependencies**:
  - Consumed by `run_e2fsck` default `IMAGE=$test_dir/image.gz`.
  - Requires `gunzip` unless `SKIP_GUNZIP=true`.
- **Integration role**:
  - Repro source of the faulty on-disk inode mode/type state under test.
- **Risks**:
  - Opaque binary; corruption intent is not self-describing without reproducing/debugging filesystem internals.
  - Regenerating image can unintentionally alter unrelated metadata and invalidate expectations.
- **Study notes**:
  - Treat as fixture artifact; pair changes to this file with synchronized `expect.1`/`expect.2` updates.

### `sources/base-system/e2fsprogs/tests/f_dir_bad_mode/name`

- **Purpose**: Human-readable test description shown by the harness in status lines.
- **Important symbols/configuration**:
  - Content: `directory with corrupted i_mode`.
- **Dependencies**:
  - Loaded by `test_one.in` as `test_description` when present.
- **Integration role**:
  - Improves report readability (`<test_name>: <description>: ok/failed`), no behavioral effect on fsck execution.
- **Risks**:
  - Low technical risk; misleading wording can confuse triage if not aligned with actual fixture semantics.
- **Study notes**:
  - Description matches the core invariant: inode mode/type corruption detection and correction.

