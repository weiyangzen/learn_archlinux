# Research: sources/base-system/e2fsprogs/tests/f_ea_checks/expect.1

Source group: `group-001667-8589ce01d965`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE: `sources/base-system/e2fsprogs/tests/f_ea_checks/expect.1`
- **Purpose**: Golden output for the **first** `e2fsck` pass on a deliberately corrupted filesystem image; validates detection and repair of extended-attribute (EA) block corruption.
- **Important symbols/configuration**:
  - `Pass 1..5` phase markers.
  - EA-specific diagnostics like `bad extended attribute block`, `hash ... invalid`, and per-inode `i_blocks ... should be ...`.
  - Interactive-repair confirmations (`Clear? yes`, `Fix? yes`) indicate test run uses auto-yes behavior.
  - Terminal assertions: `***** FILE SYSTEM WAS MODIFIED *****` and `Exit status is 1`.
- **Dependencies**:
  - Tight dependency on `e2fsck` message text and ordering.
  - Implicit dependency on harness filtering/normalization (`filter.sed`) before compare.
- **Integration role**:
  - Compared against first-run log by `tests/run_e2fsck` (`cmp/diff` against `expect.1`).
  - Encodes the expected “repair happened” behavior for this scenario.
- **Risks**:
  - Very brittle to wording/order changes across e2fsprogs versions.
  - Numeric inode/block expectations are image-specific; any fixture mutation invalidates this file.
- **Study notes**:
  - This case exercises both inode-embedded EA validation and external EA block reference cleanup, then bitmap/free-count reconciliation in pass 5.

### FILE: `sources/base-system/e2fsprogs/tests/f_ea_checks/expect.2`
- **Purpose**: Golden output for the **second** `e2fsck` pass; verifies filesystem is clean after first-pass repairs.
- **Important symbols/configuration**:
  - Minimal pass output with no repair prompts.
  - `Exit status is 0` is the key success signal.
- **Dependencies**:
  - Depends on first pass actually fixing all encoded corruptions.
  - Depends on stable clean-run status/report formatting.
- **Integration role**:
  - Used as second-run comparator in `run_e2fsck`, ensuring idempotent clean state after repair.
- **Risks**:
  - Any residual inconsistency from first run causes mismatch here.
  - Output-format drift can fail test even if behavior is correct.
- **Study notes**:
  - Pairing `expect.1` (repair) + `expect.2` (clean) is a classic regression-test pattern for fsck correctness.

### FILE: `sources/base-system/e2fsprogs/tests/f_ea_checks/image.gz`
- **Purpose**: Compressed filesystem fixture containing the corruption pattern under test.
- **Important symbols/configuration**:
  - Gzip payload name: `image.new`; compressed size ~2306 bytes, uncompressed size 524288 bytes.
  - Decompressed content identified as **Linux ext2 filesystem** image.
- **Dependencies**:
  - Consumed by `run_e2fsck` (gunzipped to temp image before invoking `e2fsck`).
  - Coupled to expected inode/block numbers in `expect.1`.
- **Integration role**:
  - Ground-truth binary input that drives both expected logs; without this exact image, expectations are not meaningful.
- **Risks**:
  - Binary fixture opacity makes manual review difficult.
  - Rebuilding/changing image silently can desynchronize both expect files.
- **Study notes**:
  - If behavior needs updates, regenerate expectations from this image (or replace image + regenerate both outputs together).

### FILE: `sources/base-system/e2fsprogs/tests/f_ea_checks/name`
- **Purpose**: Human-readable test description label: `extended attribute block checks`.
- **Important symbols/configuration**:
  - Single-line metadata used as descriptive test title.
- **Dependencies**:
  - Read by test harness/reporting flow for display context.
- **Integration role**:
  - Helps identify this fixture set in aggregated test output/failure reports.
- **Risks**:
  - Low technical risk; mainly clarity/maintainability if mislabeled.
- **Study notes**:
  - Keep aligned with actual corruption scenario to reduce triage time when failures appear.

