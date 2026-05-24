# Research: sources/base-system/e2fsprogs/tests/f_extent_int_bad_extent/expect.1

Source group: `group-001690-bb1a5fc4c9d4`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/base-system/e2fsprogs/tests/f_extent_int_bad_extent/expect.1`
- **Purpose**: Golden output for the **first fsck run** on a corrupted test image. Confirms detection and repair behavior for a bad internal extent.
- **Important symbols/configuration**:
  - `Inode 12 has an invalid extent`
  - Invalid physical block: `4294967295` (max 32-bit value, sentinel-like corruption pattern)
  - Extent length: `len 168`
  - `i_blocks` correction: `712 -> 542`
  - Large block bitmap fix set (`1090..1257` and others)
  - Exit contract: `FILE SYSTEM WAS MODIFIED` and `Exit status is 1`
- **Dependencies**: Consumed by e2fsprogs test harness comparing fsck/e2fsck stdout+status against expected transcript.
- **Integration role**: Validates the **repair pass** semantics: corruption is found, user prompts are answered `yes`, allocator/group counters are reconciled, and non-zero “modified” exit code is emitted.
- **Risks**:
  - Fragile to message text changes in fsck/e2fsck.
  - Potentially sensitive to locale/output formatting.
  - Block list specifics may change if image generation or allocator logic shifts.
- **Study notes**: This file encodes both detection correctness and repair side effects, not just error presence.

### `sources/base-system/e2fsprogs/tests/f_extent_int_bad_extent/expect.2`
- **Purpose**: Golden output for the **second fsck run** after repairs.
- **Important symbols/configuration**:
  - Clean 5-pass check with no fixes.
  - Final summary unchanged in object counts.
  - Exit contract: `Exit status is 0`.
- **Dependencies**: Same harness path as `expect.1`; usually run after applying fixes from first pass.
- **Integration role**: Verifies idempotence/stability: once repaired, filesystem checks cleanly.
- **Risks**:
  - Any residual repair bug would surface as unexpected diagnostics or non-zero exit.
  - Output drift can fail test despite correct behavior if harness does strict text matching.
- **Study notes**: Paired with `expect.1` to assert “repair then clean” lifecycle.

### `sources/base-system/e2fsprogs/tests/f_extent_int_bad_extent/image.gz`
- **Purpose**: Compressed test filesystem image containing the crafted corruption scenario.
- **Important symbols/configuration**:
  - Binary gzip payload (not human-readable in snippet).
  - Scenario label suggests internal extent corruption under `metadata_csum`.
- **Dependencies**:
  - Requires decompression and mounting/inspection via test tooling.
  - Consumed by e2fsprogs fsck test driver for deterministic replay.
- **Integration role**: Primary fixture driving both expected transcripts.
- **Risks**:
  - Binary fixture opacity makes review hard; accidental regeneration can silently alter expected block/inode outcomes.
  - Compression/container format assumptions in harness must remain stable.
- **Study notes**: To deepen analysis, inspect decompressed superblock/features and inode 12 extent tree offline.

### `sources/base-system/e2fsprogs/tests/f_extent_int_bad_extent/name`
- **Purpose**: Human-readable test title/descriptor.
- **Important symbols/configuration**:
  - `bad extent in internal extent (metadata_csum)`
- **Dependencies**: Used by test listing/reporting infrastructure for identification.
- **Integration role**: Encodes scenario intent succinctly; links fixture/output expectations to a specific feature context (`metadata_csum`).
- **Risks**: Minimal functional risk; stale wording can mislead triage if fixture behavior evolves.
- **Study notes**: Confirms this case targets extent-tree internals rather than simple leaf/data extent corruption.

