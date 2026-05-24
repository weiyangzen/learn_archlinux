# Research: sources/base-system/e2fsprogs/tests/f_dup_ba/image.gz

Source group: `group-001658-fc5b43600dba`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/base-system/e2fsprogs/tests/f_dup_ba/expect.1`
- **Purpose**: Golden output for the **first** `e2fsck` run on a corrupted bigalloc test image; expects repairs and non-zero exit.
- **Important symbols/config**:
  - Pass flow: `Pass 1`, `1B`, `1C`, `1D`, then `Pass 2-5`.
  - Inode repairs: inode `16` `i_size` (`8192 -> 409600`) and `i_blocks` (`128 -> 896`).
  - Multiply-claimed blocks: core overlap on blocks `160--239`, involving inodes `16-21` (`/5` to `/10`).
  - Repair action: `Clone multiply-claimed blocks? yes`.
  - Bitmap/accounting fixes: `Block bitmap differences: +240`; free block count fixes (group `#0` and global).
  - Final state: `***** FILE SYSTEM WAS MODIFIED *****`, exit status `1`.
- **Dependencies**: Relies on exact `e2fsck` messaging/ordering and interactive auto-yes behavior from the test harness.
- **Integration role**: Validates that duplicate-block reconciliation in bigalloc mode performs cloning + metadata/accounting correction in one repair pass.
- **Risks**:
  - Brittle against wording/order changes in `e2fsck` output.
  - Numeric expectations tightly coupled to fixture layout; small fixture/tool changes can break test.
- **Study notes**: This file encodes the “dirty-to-repaired” transition, not just error detection.

### `sources/base-system/e2fsprogs/tests/f_dup_ba/expect.2`
- **Purpose**: Golden output for the **second** `e2fsck` run after repairs; expects clean check and zero exit.
- **Important symbols/config**:
  - Only normal `Pass 1-5` output, no fix prompts.
  - Summary: `21/64 files`, `336/1024 blocks`, exit status `0`.
  - Non-contiguous metric changes to `4.8%`, reflecting post-clone layout fragmentation.
- **Dependencies**: Depends on prior successful application of `expect.1` repairs to the same filesystem state.
- **Integration role**: Confirms idempotence: after one repair cycle, rerun is clean.
- **Risks**: Performance/layout-side metrics (like fragmentation percentage) may change if allocator behavior changes.
- **Study notes**: Paired with `expect.1` to enforce a two-step regression pattern: repair first, then clean verification.

### `sources/base-system/e2fsprogs/tests/f_dup_ba/image.gz`
- **Purpose**: Compressed filesystem fixture that triggers multiply-claimed blocks under bigalloc conditions.
- **Important symbols/config**: Binary blob; internal on-disk structures are not readable from this text view.
- **Dependencies**: Consumed by test tooling that decompresses/mount-checks via `e2fsck` in `f_dup_ba`.
- **Integration role**: Canonical reproducible corruption sample driving both expected-output files.
- **Risks**:
  - Opaque artifact; hard to review diffs semantically.
  - Regeneration must stay synchronized with `expect.1`/`expect.2`.
- **Study notes**: Treat as immutable fixture unless intentionally rebaselining test expectations.

### `sources/base-system/e2fsprogs/tests/f_dup_ba/name`
- **Purpose**: Human-readable test label: `multiply claimed blocks with bigalloc`.
- **Important symbols/config**: Encodes scenario focus (`multiply claimed blocks`) + feature context (`bigalloc`).
- **Dependencies**: Used by test harness/reporting for identification.
- **Integration role**: Metadata file linking fixture/expect outputs to a specific regression scenario.
- **Risks**: Minimal; drift only if scenario intent changes without renaming.
- **Study notes**: Good anchor when scanning large test suites for bigalloc-specific corruption cases.

