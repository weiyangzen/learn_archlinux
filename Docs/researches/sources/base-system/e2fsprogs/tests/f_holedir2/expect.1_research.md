# Research: sources/base-system/e2fsprogs/tests/f_holedir2/expect.1

Source group: `group-001712-9a074e39dd14`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/base-system/e2fsprogs/tests/f_holedir2/expect.1`

- **Purpose**: Golden output for the first `fsck`/`e2fsck` run against a deliberately corrupted filesystem image.
- **Important symbols/configuration**:
  - Multi-pass checker phases (`Pass 1`..`Pass 5`).
  - Specific repair prompts/answers baked into expected transcript: `Fix? yes`, `Allocate? yes`.
  - Corruption markers:
    - Inode size mismatch (`Inode 12, i_size is 0, should be 5120`).
    - Directory block remap issue (`inode 13 block 2 should be at block 1`).
    - Unallocated directory block (`inode 12 has an unallocated block #3`).
    - Free block count mismatch (`78, counted=77`).
  - Expected post-run status: filesystem modified + `Exit status is 1`.
- **Dependencies**: Depends on deterministic checker messaging and pass order from the tested `e2fsck` build/config.
- **Integration role**: Verifies that first-pass repair behavior and diagnostics match expectations for “directory hole + zero `i_size`” corruption case.
- **Risks**:
  - Fragile against wording/output format changes in `e2fsck`.
  - Locale/version differences may break text matching without semantic regression.
- **Study notes**: Compare with `expect.2` to confirm idempotence after repairs (first run modifies, second run clean).

## `sources/base-system/e2fsprogs/tests/f_holedir2/expect.2`

- **Purpose**: Golden output for the second checker run after repairs from `expect.1` have been applied.
- **Important symbols/configuration**:
  - Same pass progression (`Pass 1`..`Pass 5`) but no repair prompts.
  - Clean summary and `Exit status is 0`.
  - Non-contiguous metric becomes `0.0%`, indicating normalized layout after fixes.
- **Dependencies**: Depends on prior successful mutation of the test image (or replayed fixed state).
- **Integration role**: Confirms post-repair consistency and no further required changes (stability/idempotence check).
- **Risks**:
  - Same output-string brittleness as `expect.1`.
  - Hidden coupling to exact block accounting output formatting.
- **Study notes**: Treat as “steady-state oracle” paired with `expect.1` “repair-state oracle”.

## `sources/base-system/e2fsprogs/tests/f_holedir2/image.gz`

- **Purpose**: Compressed test fixture image that encodes the filesystem state under test.
- **Important symbols/configuration**:
  - Binary `gzip` payload; not human-readable in this view.
  - Likely contains the crafted corruption scenario referenced by the test name and expectations.
- **Dependencies**:
  - Requires decompression and mounting/inspection tooling in test harness.
  - Consumed by `e2fsck` test driver scripts (not shown here).
- **Integration role**: Primary input artifact; `expect.1`/`expect.2` are behavioral assertions over runs against this image.
- **Risks**:
  - Opaque binary makes review/audit harder without reproduction tooling.
  - Any accidental regeneration can invalidate both expected transcripts.
- **Study notes**: For deeper analysis, decompress and inspect superblock/inode tables to map exact corruption points to transcript lines.

## `sources/base-system/e2fsprogs/tests/f_holedir2/name`

- **Purpose**: Human-readable test description: `directories with holes and zero i_size`.
- **Important symbols/configuration**: Encodes scenario intent in plain text; acts as concise metadata.
- **Dependencies**: Minimal; likely consumed by test listing/reporting tooling.
- **Integration role**: Documents why this fixture exists and what edge case it targets.
- **Risks**:
  - If description diverges from actual fixture behavior, maintainers may misinterpret failures.
- **Study notes**: Aligns directly with observed `expect.1` anomalies (directory holes + inode size correction), increasing confidence in test intent clarity.

