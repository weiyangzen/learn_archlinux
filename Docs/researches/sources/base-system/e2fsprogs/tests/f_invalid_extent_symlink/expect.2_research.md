# Research: sources/base-system/e2fsprogs/tests/f_invalid_extent_symlink/expect.2

Source group: `group-001734-b66e4f941ad0`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/base-system/e2fsprogs/tests/f_invalid_extent_symlink/expect.1`

- **Purpose**: Golden output for the first `e2fsck` run on a corrupted test image where an invalid symlink inode is detected and repaired.
- **Important symbols/configuration**:
  - `Symlink /a (inode #12) is invalid.`
  - Interactive repair prompt/result: `Clear? yes`
  - `***** FILE SYSTEM WAS MODIFIED *****`
  - `Exit status is 1` (non-clean fs; fixes were applied).
- **Dependencies**:
  - Depends on `e2fsck` pass behavior/messages (Pass 1–5 text and summary format).
  - Depends on harness expecting an interactive “yes” response path.
- **Integration role**:
  - Validates that invalid extent-mapped symlinks are caught in directory checks (Pass 2) and cleared.
  - Serves as phase-1 baseline before a clean follow-up check.
- **Risks**:
  - Fragile against message wording/format changes across `e2fsprogs` versions.
  - Locale/output variation could break strict text matching.
- **Study notes**:
  - Non-contiguous metric changes here (`9.1%`) indicate extent/layout side effects from repair.
  - Exit code semantics are key: `1` means corrected inconsistencies, not fatal failure.

## FILE: `sources/base-system/e2fsprogs/tests/f_invalid_extent_symlink/expect.2`

- **Purpose**: Golden output for the second `e2fsck` run after repair, confirming filesystem consistency.
- **Important symbols/configuration**:
  - No invalid symlink warning appears.
  - No “FILE SYSTEM WAS MODIFIED” banner.
  - `Exit status is 0` (clean).
  - Summary shows `0.0% non-contiguous`.
- **Dependencies**:
  - Relies on first run having applied fixes successfully.
  - Depends on stable `e2fsck` clean-run output format.
- **Integration role**:
  - Verifies idempotence: once repaired, rerun should be clean and non-modifying.
  - Completes the two-step corruption→repair→clean validation pattern.
- **Risks**:
  - Same output-format brittleness as `expect.1`.
  - If repair logic changes, numeric summary fields may drift and fail tests.
- **Study notes**:
  - Pairing `expect.1` + `expect.2` encodes both detection/remediation and post-remediation stability.

## FILE: `sources/base-system/e2fsprogs/tests/f_invalid_extent_symlink/image.gz`

- **Purpose**: Compressed filesystem image fixture containing the crafted corruption scenario.
- **Important symbols/configuration**:
  - Binary gzip payload (not human-readable in this view).
  - File name and sibling metadata imply it contains an extent-mapped symlink corruption case.
- **Dependencies**:
  - Requires test harness support to decompress/mount or feed to `e2fsck`.
  - Coupled to expected outputs in `expect.1`/`expect.2`.
- **Integration role**:
  - Primary input artifact that triggers the specific invalid-symlink code path.
- **Risks**:
  - Opaque binary fixture: hard to review diffs semantically.
  - Potential incompatibility if future tooling changes image assumptions/features.
- **Study notes**:
  - For deeper analysis, inspect with `gunzip` + ext filesystem debug tools (`debugfs`, `dumpe2fs`, `e2fsck -fn`) in a controlled environment.

## FILE: `sources/base-system/e2fsprogs/tests/f_invalid_extent_symlink/name`

- **Purpose**: Human-readable test descriptor.
- **Important symbols/configuration**:
  - Text: `extent-mapped symlink with two blocks`.
- **Dependencies**:
  - Likely consumed by the test framework for labeling/reporting.
- **Integration role**:
  - Documents scenario intent succinctly; links fixture behavior to a specific filesystem structure case.
- **Risks**:
  - Minimal technical risk; mismatch risk if descriptor drifts from actual fixture behavior.
- **Study notes**:
  - Confirms test focus is not generic symlink corruption, but extent-mapped symlink layout spanning two blocks.

