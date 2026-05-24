# Research: sources/base-system/e2fsprogs/tests/f_baddotdir/expect.1

Source group: `group-001613-908a43b0d5a5`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/base-system/e2fsprogs/tests/f_baddotdir/expect.1`
- **Purpose**: Golden output for the *first* `e2fsck` run against a deliberately corrupted filesystem image with bad `.`/`..` directory entries.
- **Important symbols/configuration**:
  - `Pass 1..5` phases map to standard `e2fsck` check flow.
  - Multiple repair prompts (`Fix? yes`, `Split? yes`) indicate expected interactive auto-accept behavior in the test harness.
  - Expected mutation markers: `FILE SYSTEM WAS MODIFIED`, `Exit status is 1`.
- **Dependencies**:
  - `e2fsck` output format and pass sequencing.
  - Test harness that feeds yes-responses and captures stdout/stderr deterministically.
- **Integration role**:
  - Verifies detection and repair of malformed/missing `.` and `..` entries, bad ordering, non-null-terminated entries, and resulting group summary count adjustments.
- **Risks**:
  - Highly brittle to upstream text changes in `e2fsck` messages, punctuation, inode numbering, or prompt wording.
  - Locale/output-format differences can break match-based tests.
- **Study notes**:
  - Key semantic assertion is “first run repairs and exits non-zero because FS changed,” not exact prose.
  - The listed inode paths (`/a`..`/f`) reveal targeted corruption scenarios for directory connectivity and entry structure.

### `sources/base-system/e2fsprogs/tests/f_baddotdir/expect.2`
- **Purpose**: Golden output for the *second* `e2fsck` run after repairs from `expect.1`.
- **Important symbols/configuration**:
  - Clean `Pass 1..5` with no fixes prompted.
  - Final `Exit status is 0` confirms filesystem consistency post-repair.
- **Dependencies**:
  - Same `e2fsck` output contract and harness behavior as `expect.1`.
- **Integration role**:
  - Confirms idempotence/stability: after one corrective run, subsequent check is clean.
- **Risks**:
  - Also brittle to output wording/order changes.
- **Study notes**:
  - Paired with `expect.1`, this forms a two-phase regression pattern: “repair then verify clean.”

### `sources/base-system/e2fsprogs/tests/f_baddotdir/image.gz`
- **Purpose**: Compressed filesystem test fixture containing the crafted corruption used by this case.
- **Important symbols/configuration**:
  - Binary `.gz` payload; direct semantic details are not visible in this text view.
- **Dependencies**:
  - Decompression support in test setup.
  - Compatibility with expected filesystem format consumed by `e2fsck`.
- **Integration role**:
  - Provides reproducible on-disk state that triggers the exact repair flow validated by `expect.1`/`expect.2`.
- **Risks**:
  - Opaque binary artifact is hard to review; accidental regeneration can silently change inode/layout expectations and break golden outputs.
- **Study notes**:
  - If deeper analysis is needed, inspect via `gzip -dc` + filesystem debug tools (`debugfs`, `dumpe2fs`) to map corruption points to expected messages.

### `sources/base-system/e2fsprogs/tests/f_baddotdir/name`
- **Purpose**: Human-readable test title: `bad '.' and '..' entries`.
- **Important symbols/configuration**:
  - Concise descriptor used by test listing/reporting infrastructure.
- **Dependencies**:
  - Test harness conventions for `name` metadata files.
- **Integration role**:
  - Improves discoverability and intent clarity for this regression case.
- **Risks**:
  - Minimal technical risk; mostly documentation/labeling.
- **Study notes**:
  - Aligns directly with the corruption types exercised in `expect.1`.

