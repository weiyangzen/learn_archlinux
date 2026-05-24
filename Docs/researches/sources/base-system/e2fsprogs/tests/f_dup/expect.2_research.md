# Research: sources/base-system/e2fsprogs/tests/f_dup/expect.2

Source group: `group-001654-80549b1ac4da`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/base-system/e2fsprogs/tests/f_dup/expect.1`
- **Purpose**: Golden output for the first `e2fsck` run on a deliberately corrupted filesystem where two files share data blocks.
- **Important symbols/config**:
  - Detects duplicate block ownership in **inode 12** (`/termcap`) and **inode 13** (`/motd`) for blocks `25--26`.
  - Exercises extra repair passes: `Pass 1B/1C/1D`.
  - Interactive repair decisions encoded in output: `Clone multiply-claimed blocks? yes`, plus bitmap/free-count fixes (`Fix? yes`).
  - Expected terminal state: `FILE SYSTEM WAS MODIFIED`, `Exit status is 1`.
- **Dependencies**: `e2fsck` message format, pass ordering, inode/path reporting, and test harness answer scripting (implied by `yes` responses).
- **Integration role**: Baseline for “dirty image + repairs applied” phase in regression tests.
- **Risks**:
  - Highly brittle to `e2fsck` output wording, locale, or pass text changes.
  - Embedded timestamps/path strings can break on formatting changes.
- **Study notes**:
  - Treat as behavior contract for duplicate-block reconciliation plus metadata/bitmap cleanup.
  - Compare with `expect.2` to confirm idempotence after repair.

### `sources/base-system/e2fsprogs/tests/f_dup/expect.2`
- **Purpose**: Golden output for the second `e2fsck` run after repairs.
- **Important symbols/config**:
  - Only normal `Pass 1..5`; no duplicate-block repair prompts.
  - Clean outcome: `Exit status is 0`.
  - Filesystem summary remains `13/16 files`, `40/100 blocks` (non-contiguous percentage differs from `expect.1`).
- **Dependencies**: Stable normal-pass output from `e2fsck`.
- **Integration role**: Verifies repaired image is consistent and no further modifications are needed.
- **Risks**:
  - Same output-fragility risk (text/format/version/locale).
- **Study notes**:
  - Paired with `expect.1` to test “repair then clean recheck” lifecycle.

### `sources/base-system/e2fsprogs/tests/f_dup/image.gz`
- **Purpose**: Compressed binary test fixture (filesystem image) used as input for the duplicate-block scenario.
- **Important symbols/config**:
  - Binary `gzip` payload; not human-readable in this chunk.
  - Filename implies canonical image for `f_dup` test case.
- **Dependencies**: Test harness must decompress/read raw fs image; `e2fsck` operates against it.
- **Integration role**: Source corruption state that triggers expected `expect.1` behavior.
- **Risks**:
  - Binary fixture can be accidentally altered by tooling/transfers, silently invalidating tests.
  - Compression/container differences are possible if regenerated with different tools/options.
- **Study notes**:
  - Validate via checksum in CI (if available).
  - If behavior drifts, inspect decompressed image structure before updating expectations.

### `sources/base-system/e2fsprogs/tests/f_dup/name`
- **Purpose**: Human-readable test descriptor: `blocks claimed by two different files`.
- **Important symbols/config**: Single-line scenario label.
- **Dependencies**: Consumed by test listing/reporting tooling (inferred from common e2fsprogs test layout).
- **Integration role**: Identifies the intent of the `f_dup` fixture/expectation pair in test outputs.
- **Risks**: Low; mostly cosmetic unless harness parses it strictly.
- **Study notes**:
  - Useful anchor when mapping failures to corruption class (duplicate block claims).

