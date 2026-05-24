# Research: sources/base-system/e2fsprogs/tests/f_bad_fname/expect.1

Source group: `group-001604-4dc13c980cc4`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/base-system/e2fsprogs/tests/f_bad_fname/expect.1`
- **Purpose**: Golden output for the **first `e2fsck` run** on a deliberately corrupted test filesystem image.
- **Important symbols/configuration**:
  - Shows `e2fsck` pass flow (`Pass 1`..`Pass 5`).
  - Captures interactive repair decisions (`Clear flag? yes`, `Fix? yes`, `Rename ... yes`).
  - Encodes expected mutation state: `FILE SYSTEM WAS MODIFIED` and `Exit status is 1`.
- **Dependencies**:
  - Exact `e2fsck` message text and prompt wording.
  - Test harness logic that compares command output to this fixture.
- **Integration role**:
  - Validates detection/repair of:
    - invalid `ea_inode` flag on non-regular inode,
    - illegal UTF-8 directory entry names,
    - duplicate/non-unique directory entries in a case-insensitive directory path (`/ci_dir`).
- **Risks**:
  - Brittle against upstream wording changes in `e2fsck` output.
  - Potential locale/encoding sensitivity around rendered bad filename bytes.
- **Study notes**:
  - This file asserts “repair happened” behavior, not just detection.
  - `Exit status 1` is semantically important: modified-but-successful repair path.

### `sources/base-system/e2fsprogs/tests/f_bad_fname/expect.2`
- **Purpose**: Golden output for the **second `e2fsck` run** after repairs were applied.
- **Important symbols/configuration**:
  - Clean pass sequence with no fix prompts.
  - Ends with `Exit status is 0`.
- **Dependencies**:
  - Same output-comparison harness and stable `e2fsck` messaging.
- **Integration role**:
  - Confirms idempotence: after first repair run, filesystem checks cleanly.
- **Risks**:
  - Also brittle to textual drift in `e2fsck` status lines.
- **Study notes**:
  - Together with `expect.1`, forms a two-phase regression pattern: “dirty->fixed->clean”.

### `sources/base-system/e2fsprogs/tests/f_bad_fname/image.gz`
- **Purpose**: Compressed filesystem test image containing the crafted corruption scenario.
- **Important symbols/configuration**:
  - Binary gzip payload; structure/content not directly inspectable from provided chunk.
- **Dependencies**:
  - Decompression support in test setup.
  - `e2fsck` behavior against this exact on-disk layout.
- **Integration role**:
  - Primary input artifact that triggers the failure/fix path asserted by `expect.1`/`expect.2`.
- **Risks**:
  - Binary fixture opacity makes intent hard to review without regenerators/docs.
  - If fixture creation process is undocumented, maintenance/debugging is harder.
- **Study notes**:
  - Treat as immutable test corpus unless there is a controlled regeneration workflow.

### `sources/base-system/e2fsprogs/tests/f_bad_fname/name`
- **Purpose**: Human-readable short description of the test case.
- **Important symbols/configuration**:
  - Text: `case-insensitive directory with broken file names`.
- **Dependencies**:
  - Consumed by test listing/reporting conventions in the surrounding test framework.
- **Integration role**:
  - Labels the scenario and clarifies intent at a glance.
- **Risks**:
  - Minimal technical detail; easy to misread scope without checking expect files.
- **Study notes**:
  - The phrase “case-insensitive directory” aligns with duplicate/non-unique filename handling in `expect.1`.

