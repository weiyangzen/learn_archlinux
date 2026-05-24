# Research: sources/base-system/e2fsprogs/tests/f_end-bitmap/image.gz

Source group: `group-001681-c9700e21b7f3`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/base-system/e2fsprogs/tests/f_end-bitmap/expect.1`

- **Purpose**: Golden output for the **first** `e2fsck` run on a deliberately corrupted ext filesystem image.
- **Important symbols/configuration**:
  - `Filesystem did not have a UUID; generating one.`
  - Pass sequence `Pass 1` … `Pass 5`.
  - Detected issues:
    - `Free blocks count wrong for group #0 (44, counted=63).`
    - `Padding at end of inode bitmap is not set.`
    - `Padding at end of block bitmap is not set.`
  - Auto-fix prompts resolved as `Fix? yes`.
  - Mutation marker: `***** FILE SYSTEM WAS MODIFIED *****`.
  - Exit contract: `Exit status is 1` (changes were required).
- **Dependencies**: Depends on `e2fsck` output format and test harness behavior that captures stdout/stderr and exit code.
- **Integration role**: Verifies that corruption at bitmap tails is detected and repaired on first pass.
- **Risks**:
  - Output-string brittleness across `e2fsprogs` versions/locales.
  - UUID-generation line can be environment/image-state sensitive.
- **Study notes**: This file encodes both semantic checks (detected corruption) and behavioral checks (non-zero exit after modification).

---

### `sources/base-system/e2fsprogs/tests/f_end-bitmap/expect.2`

- **Purpose**: Golden output for the **second** `e2fsck` run after first-pass repair.
- **Important symbols/configuration**:
  - Same pass sequence `Pass 1` … `Pass 5`.
  - No fix prompts, no modification banner.
  - Exit contract: `Exit status is 0`.
- **Dependencies**: Requires first run to have persisted repairs to the same filesystem image state.
- **Integration role**: Confirms idempotence/cleanliness after repair (no remaining bitmap-tail inconsistency).
- **Risks**:
  - Any extra warning text or changed ordering can break strict expected-output comparisons.
- **Study notes**: Pairing with `expect.1` implements a two-phase regression pattern: “repair then clean recheck.”

---

### `sources/base-system/e2fsprogs/tests/f_end-bitmap/image.gz`

- **Purpose**: Compressed filesystem fixture used as test input.
- **Important symbols/configuration**: Binary gzip payload (`image.gz`), not human-readable in this manifest view.
- **Dependencies**: Requires decompression and the test harness that feeds it into `e2fsck`.
- **Integration role**: Encodes the precise on-disk corruption scenario needed to trigger end-of-bitmap padding errors.
- **Risks**:
  - Fixture opacity makes review/audit difficult without decoding tools.
  - Binary fixture can silently drift if regenerated with different mkfs/e2fsprogs behavior.
- **Study notes**: To deepen analysis, inspect the harness step that unpacks/mount-checks this image and how it is reset between run 1 and run 2.

---

### `sources/base-system/e2fsprogs/tests/f_end-bitmap/name`

- **Purpose**: Human-readable test descriptor.
- **Important symbols/configuration**: `corruption at end of block bitmap`.
- **Dependencies**: Consumed by test listing/reporting infrastructure.
- **Integration role**: Labels the scenario in aggregated test output, linking fixture and expected transcripts to intent.
- **Risks**: Name mentions block bitmap specifically, while `expect.1` also checks inode bitmap padding; possible scope mismatch in wording.
- **Study notes**: Useful anchor when mapping failing CI logs back to this test directory.

