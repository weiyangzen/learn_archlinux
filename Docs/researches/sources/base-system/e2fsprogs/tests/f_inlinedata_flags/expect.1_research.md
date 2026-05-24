# Research: sources/base-system/e2fsprogs/tests/f_inlinedata_flags/expect.1

Source group: `group-001728-5563580581fe`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/base-system/e2fsprogs/tests/f_inlinedata_flags/expect.1`
- **Purpose**: Golden output for the first `e2fsck` run on a deliberately inconsistent filesystem image.
- **Important symbols/config**:
  - `INLINE_DATA_FL` inode flag appears on inode `12` without superblock inline-data support.
  - Inode `13` contains inline data while superblock lacks `INLINE_DATA` feature.
  - Interactive repair prompts are answered `yes` (`Clear? yes`, `Fix? yes`).
  - Ends with `FILE SYSTEM WAS MODIFIED` and `Exit status is 1` (expected when fixes are applied).
- **Dependencies**:
  - `e2fsck` pass flow and message text (`Pass 1..5`).
  - A harness that compares command output to this exact expected transcript.
- **Integration role**: Validates that checker detects/repairs invalid inline-data flag/feature mismatches and updates inode/free-inode accounting.
- **Risks**:
  - Very brittle to wording/format changes in `e2fsck`, locale, or prompt style.
  - Hard-coded inode numbers and counts tie it tightly to a specific test image layout.
- **Study notes**:
  - This captures the “repair run” behavior: detect corruption, repair metadata, return nonzero (`1`) due to modifications.

### `sources/base-system/e2fsprogs/tests/f_inlinedata_flags/expect.2`
- **Purpose**: Golden output for the second `e2fsck` run after repairs.
- **Important symbols/config**:
  - Same 5-pass structure but no error/fix prompts.
  - Ends with filesystem summary and `Exit status is 0`.
- **Dependencies**:
  - Same output-matching harness and stable `e2fsck` text formatting.
- **Integration role**: Confirms idempotence/post-repair cleanliness (no remaining inline-data inconsistency).
- **Risks**:
  - Also text-fragile; any summary formatting changes can break test despite correct behavior.
- **Study notes**:
  - Together with `expect.1`, this forms a two-phase test: “fix needed” then “clean”.

### `sources/base-system/e2fsprogs/tests/f_inlinedata_flags/image.gz`
- **Purpose**: Compressed binary filesystem fixture used as test input.
- **Important symbols/config**:
  - Binary gzip payload; contents not human-readable in this view.
  - By surrounding files, it likely encodes the inline-data flag/feature mismatch scenario.
- **Dependencies**:
  - Test harness must decompress/load this image consistently before running checker.
- **Integration role**: Source artifact that triggers the exact inode/superblock inconsistencies validated by `expect.1`/`expect.2`.
- **Risks**:
  - Opaque fixture makes intent hard to audit without reconstruction tooling.
  - Regenerating image can invalidate expected inode numbers/counts.
- **Study notes**:
  - If behavior drifts, inspect by decompressing and running controlled `e2fsck` reproductions.

### `sources/base-system/e2fsprogs/tests/f_inlinedata_flags/name`
- **Purpose**: Human-readable test description label.
- **Important symbols/config**:
  - Text: `check incorrect inline_data flags`.
- **Dependencies**:
  - Consumed by test listing/reporting infrastructure.
- **Integration role**: Documents test intent and improves diagnostics/readability in suite output.
- **Risks**:
  - Minimal technical risk; mismatch between label and actual fixture behavior can mislead maintainers.
- **Study notes**:
  - Name aligns with observed checks: invalid inode inline-data flags vs superblock feature bits.

