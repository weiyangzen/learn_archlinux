# Research: sources/base-system/e2fsprogs/tests/f_badsymlinks/expect.2

Source group: `group-001621-0cd64f9892ce`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/base-system/e2fsprogs/tests/f_badsymlinks/expect.1`
- **Purpose:** Golden output for the first `e2fsck` run on a deliberately corrupted filesystem image containing bad symlinks.
- **Important symbols/configuration:**  
  - `Pass 1..5` flow confirms full fsck pipeline coverage.  
  - Explicit corruption cases: immutable/append flags on symlink-like inodes (`18`, `20`), illegal block in inode `19`, oversize symlink inode `21`, multiple invalid symlink paths (`/empty_link`, `/long_fastlink`, etc.).  
  - Interactive repair decisions are all `yes`.  
  - Expected outcome: filesystem modified, `Exit status is 1`.
- **Dependencies:** Tied to exact `e2fsck` diagnostic strings and test image inode/block layout.
- **Integration role:** Validates that fsck detects and repairs specific symlink corruption classes and updates block/group summaries.
- **Risks:** Highly output-string-sensitive; wording, ordering, or accounting changes across `e2fsprogs` versions can break test expectations even with correct behavior.
- **Study notes:** Good reference for mapping corruption type -> expected fsck remediation path.

### `sources/base-system/e2fsprogs/tests/f_badsymlinks/expect.2`
- **Purpose:** Golden output for the second `e2fsck` run after repairs.
- **Important symbols/configuration:**  
  - Same `Pass 1..5` sequence but no findings.  
  - Final state line shows `13/32 files`, `23/1024 blocks`, and `Exit status is 0`.
- **Dependencies:** Assumes first run fully repaired image and no residual inconsistencies remain.
- **Integration role:** Confirms idempotency/cleanliness after repair: re-run should be non-modifying and successful.
- **Risks:** Can fail if first-pass repair semantics or summary formatting change.
- **Study notes:** Paired with `expect.1` to enforce “repair then clean” behavior.

### `sources/base-system/e2fsprogs/tests/f_badsymlinks/image.gz`
- **Purpose:** Compressed test filesystem image used as the corruption fixture.
- **Important symbols/configuration:** Binary gzip payload (named `sav` in header) containing crafted inode/symlink corruption matching `expect.1` cases.
- **Dependencies:** Requires test harness steps to decompress/mount-or-check via `e2fsck` in controlled mode.
- **Integration role:** Ground-truth input that drives deterministic fsck diagnostics and repair actions.
- **Risks:** Opaque binary fixture is hard to audit; any accidental regeneration can silently alter inode numbers/blocks and invalidate expectations.
- **Study notes:** To inspect internals, decompress then examine with ext tools (`debugfs`, `dumpe2fs`, `e2fsck -n`).

### `sources/base-system/e2fsprogs/tests/f_badsymlinks/name`
- **Purpose:** Human-readable label for the test case: `corrupted symlinks`.
- **Important symbols/configuration:** Single-line descriptor used by test listings/reporting.
- **Dependencies:** Consumed by test framework metadata display.
- **Integration role:** Improves discoverability and intent clarity in test runs.
- **Risks:** Minimal functional risk; mostly naming consistency.
- **Study notes:** Useful anchor when scanning large test suites for symlink-related corruption coverage.

