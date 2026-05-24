# Research: sources/base-system/e2fsprogs/tests/f_extents2/image.gz

Source group: `group-001699-8208c91097fc`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/base-system/e2fsprogs/tests/f_extents2/expect.1`
- **Purpose**: Golden output for the first `e2fsck` run on a deliberately corrupted extents filesystem image.
- **Important symbols/config**:
  - Starts at `Pass 1` and includes `Pass 1B/1C/1D` (multiply-claimed block reconciliation), then `Pass 2-5`.
  - Prompts and affirmative actions: `Clear? yes`, `Fix? yes`, `Clone multiply-claimed blocks? yes`.
  - Corruption cases exercised: out-of-order extents, invalid physical blocks, invalid extent length, wrong `i_size`, wrong `i_blocks`, multiply-claimed blocks, bitmap/free-count inconsistencies.
  - Terminal assertions: `***** FILE SYSTEM WAS MODIFIED *****` and `Exit status is 1`.
- **Dependencies**: Tied to `e2fsck` diagnostic text format and the crafted image (`image.gz`).
- **Integration role**: Verifies repair behavior and expected non-zero status when fixes are applied.
- **Risks**:
  - Highly brittle to output wording/format changes, prompt policy changes, localization, or timestamp formatting.
  - Implicitly assumes deterministic inode/file mapping and block allocation behavior.
- **Study notes**: This file encodes the “repair required” phase of a two-step test; it is the behavioral contract for corruption detection + correction paths in extent handling.

### `sources/base-system/e2fsprogs/tests/f_extents2/expect.2`
- **Purpose**: Golden output for the follow-up `e2fsck` run after repairs.
- **Important symbols/config**:
  - Clean pass progression only: `Pass 1` through `Pass 5` with no fixes/prompts.
  - Terminal assertion: `Exit status is 0`.
- **Dependencies**: Depends on prior successful mutation of the filesystem state from the first run.
- **Integration role**: Confirms idempotence/cleanliness after repair; ensures no residual structural errors.
- **Risks**:
  - Also brittle to textual output drift.
  - Fails if first-stage repair semantics change and leave different post-repair layout.
- **Study notes**: Complements `expect.1`; together they validate “dirty then clean” lifecycle for this corruption scenario.

### `sources/base-system/e2fsprogs/tests/f_extents2/image.gz`
- **Purpose**: Compressed test filesystem image used as input corpus for the extents corruption test.
- **Important symbols/config**:
  - Binary gzip payload; contents are not human-readable in this view.
  - Expected outputs indicate it contains crafted extent metadata faults and multiply-claimed blocks.
- **Dependencies**: Consumed by the e2fsprogs test harness and `e2fsck`.
- **Integration role**: Primary fixture that drives both expected transcripts (`expect.1`, `expect.2`).
- **Risks**:
  - Opaque binary fixture makes intent harder to audit without regeneration scripts or decoded inspection.
  - Any accidental image drift invalidates both expect files.
- **Study notes**: To study deeply, decompress and inspect with filesystem/debug tools (`debugfs`, `dumpe2fs`, test harness generators) rather than relying on raw bytes.

### `sources/base-system/e2fsprogs/tests/f_extents2/name`
- **Purpose**: Short human-readable descriptor for the test case.
- **Important symbols/config**: `"multiply claimed blocks in extents and other illegal extents"`.
- **Dependencies**: Used by test listing/reporting metadata in the suite.
- **Integration role**: Documents the scenario focus and helps identify this test among many e2fsprogs fixtures.
- **Risks**: Minimal technical risk; naming drift can reduce discoverability if it diverges from actual fixture behavior.
- **Study notes**: Accurately matches the corruption patterns evidenced in `expect.1`.

