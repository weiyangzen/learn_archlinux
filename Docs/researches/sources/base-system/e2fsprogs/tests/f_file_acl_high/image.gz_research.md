# Research: sources/base-system/e2fsprogs/tests/f_file_acl_high/image.gz

Source group: `group-001702-3d3c8ff4f86a`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/base-system/e2fsprogs/tests/f_file_acl_high/expect.1`
- **Purpose**: Expected `e2fsck` transcript for the first run on a deliberately inconsistent filesystem image.
- **Important symbols/config**:
  - `i_file_acl_hi for inode 12 (/motd) is 2, should be zero.`
  - Interactive repair prompt: `Clear? yes`
  - Final state: `FILE SYSTEM WAS MODIFIED`, `Exit status is 1`
- **Dependencies**: Relies on `e2fsck` output format and pass ordering (`Pass 1`..`Pass 5`), plus the test fixture image (`image.gz`).
- **Integration role**: Acts as a regression oracle proving that fsck detects and repairs non-zero high ACL bits (`i_file_acl_hi`) on inode metadata.
- **Risks**:
  - Fragile against wording/output changes in newer `e2fsck`.
  - Assumes deterministic inode/path mapping (`inode 12` == `/motd`).
- **Study notes**: Exit code `1` is part of expected behavior here (errors corrected), not a test failure by itself.

### `sources/base-system/e2fsprogs/tests/f_file_acl_high/expect.2`
- **Purpose**: Expected transcript for a second `e2fsck` run after repair.
- **Important symbols/config**:
  - No ACL-high warning appears.
  - No modification banner.
  - `Exit status is 0` (clean filesystem).
- **Dependencies**: Depends on prior successful fix represented by `expect.1`; same tool/output structure as first pass.
- **Integration role**: Verifies idempotence/cleanliness after repair (detect-once, then clean).
- **Risks**:
  - Same output brittleness as `expect.1`.
  - If fixture generation changes, block/inode summary counts may drift and break strict comparisons.
- **Study notes**: Together, `expect.1` + `expect.2` encode a two-phase repair test pattern common in fsck suites.

### `sources/base-system/e2fsprogs/tests/f_file_acl_high/image.gz`
- **Purpose**: Compressed filesystem fixture used by the test case.
- **Important symbols/config**: Binary gzip payload; content not human-readable in this view.
- **Dependencies**: Consumed by the e2fsprogs test harness and `e2fsck`; likely unpacked/restored before each test run.
- **Integration role**: Provides the reproducible on-disk state that triggers the `i_file_acl_hi` inconsistency reported in `expect.1`.
- **Risks**:
  - Opaque binary fixture is hard to review and maintain.
  - Regeneration without stable tooling may invalidate expected transcripts.
- **Study notes**: To deepen analysis, inspect decompressed image metadata (`file`, `dumpe2fs`, debugfs) in a controlled local run.

### `sources/base-system/e2fsprogs/tests/f_file_acl_high/name`
- **Purpose**: Human-readable one-line test description.
- **Important symbols/config**: `i_file_acl_high should be zero`
- **Dependencies**: Used by test listing/reporting layers to label this case.
- **Integration role**: Documents the invariant being tested, matching the failure/fix behavior in `expect.1`/`expect.2`.
- **Risks**: Minimal; only risk is drift if test behavior changes but name is not updated.
- **Study notes**: Confirms test intent is specifically the high 32-bit ACL field sanity, not generic inode corruption.

