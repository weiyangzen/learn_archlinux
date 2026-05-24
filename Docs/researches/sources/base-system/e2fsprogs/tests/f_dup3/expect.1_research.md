# Research: sources/base-system/e2fsprogs/tests/f_dup3/expect.1

Source group: `group-001656-796f28a221d8`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/base-system/e2fsprogs/tests/f_dup3/expect.1`

- **Purpose**: Golden expected output for the first `e2fsck` run on a deliberately corrupted ext* test image where duplicate block references and metadata inconsistencies exist.
- **Important symbols/configuration**:
  - Multi-pass repair flow: `Pass 1`, `1B`, `1C`, `1D`, then `Pass 2-5`.
  - Interactive repair answers are encoded as expected `yes` decisions (`Fix? yes`, `Clone multiply-claimed blocks? yes`, `Salvage? yes`).
  - Expected terminal outcome: filesystem modified and `Exit status is 1`.
- **Dependencies**:
  - Depends on `e2fsck` message wording and pass structure.
  - Coupled to the specific corrupted fixture (`image.gz`) and to prompts/answers used by the test harness.
- **Integration role**:
  - Acts as regression oracle for first-pass recovery behavior in `f_dup3` test scenario.
  - Validates that duplicate-claimed blocks are detected, cloned, directory damage is salvaged, and bitmap/group counts are repaired.
- **Risks**:
  - Highly brittle to output text changes (wording, spacing, timestamps, inode numbers, block numbers).
  - Locale/version differences in `e2fsck` could cause false failures.
- **Study notes**:
  - This is a “repair-needed” phase expectation: modifications are required, so non-zero status is expected and correct.

## `sources/base-system/e2fsprogs/tests/f_dup3/expect.2`

- **Purpose**: Golden expected output for a follow-up `e2fsck` run after repairs from pass 1 are applied.
- **Important symbols/configuration**:
  - Clean five-pass check with no fix prompts.
  - Expected terminal outcome: `Exit status is 0`.
- **Dependencies**:
  - Depends on prior run having successfully normalized the filesystem image state.
  - Coupled to same `e2fsck` output format constraints as `expect.1`.
- **Integration role**:
  - Verifies idempotence/cleanliness after repair: second check should find no remaining inconsistencies.
- **Risks**:
  - Same text-fragility risk as `expect.1`.
  - Any repair algorithm change that still yields valid FS but different counters/text could break this oracle.
- **Study notes**:
  - Together with `expect.1`, this forms a two-phase test: “repair then verify clean.”

## `sources/base-system/e2fsprogs/tests/f_dup3/image.gz`

- **Purpose**: Compressed binary fixture image used as corrupted input for the `f_dup3` scenario.
- **Important symbols/configuration**:
  - Gzip-compressed payload (`.gz`), likely an ext filesystem image crafted to contain duplicate block claims and related inconsistencies.
- **Dependencies**:
  - Consumed by test harness and `e2fsck` runtime during fixture setup/execution.
- **Integration role**:
  - Provides deterministic corrupted on-disk state needed to trigger the exact recovery path asserted by `expect.1` and `expect.2`.
- **Risks**:
  - Binary fixture opacity: corruption intent is not self-documenting without decompressing/mounting/forensic tooling.
  - Fixture drift or recompression differences can silently invalidate textual expectations.
- **Study notes**:
  - For deeper analysis, inspect decompressed image metadata (superblock, inode/block maps) with ext tools rather than relying on raw blob bytes.

## `sources/base-system/e2fsprogs/tests/f_dup3/name`

- **Purpose**: Human-readable test descriptor.
- **Important symbols/configuration**:
  - Text: `blocks claimed by one file multiple times`.
- **Dependencies**:
  - Referenced by test framework/reporting for scenario naming.
- **Integration role**:
  - Documents the intent of the `f_dup3` fixture and expected behavior at a glance.
- **Risks**:
  - Description is concise but ambiguous versus observed data (sample output shows multiple inodes with self-duplicate claims), so readers may over-assume single-file scope.
- **Study notes**:
  - Treat as intent label, not a full specification; `expect.*` files are the authoritative behavioral spec.

