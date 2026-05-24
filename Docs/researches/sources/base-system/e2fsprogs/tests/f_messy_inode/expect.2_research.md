# Research: sources/base-system/e2fsprogs/tests/f_messy_inode/expect.2

Source group: `group-001748-5396f3a3ec32`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/base-system/e2fsprogs/tests/f_messy_inode/expect.1`

- **Purpose**: Golden output for the **first** `e2fsck` run on a deliberately corrupted filesystem image.
- **Important symbols/config observed in output**:
  - Pass flow: `Pass 1` → `Pass 5`.
  - Repairs tied to inode 14 (`/MAKEDEV`), including:
    - illegal block pointers (`4294901760`) cleared,
    - `i_size` corrected to `2048`,
    - `i_blocks` corrected to `4`,
    - `i_file_acl` cleared to zero.
  - Bitmap/accounting repairs: `Block bitmap differences:  -(43--49)` and free block count fixes.
  - Terminal expectations: `***** FILE SYSTEM WAS MODIFIED *****` and `Exit status is 1`.
- **Dependencies**:
  - Consumed by `tests/run_e2fsck` as `EXP1` (via default `defaults/f_script`).
  - Compared with `cmp` after output filtering (`filter.sed`).
  - Depends on `e2fsck` running in auto-fix mode (default `FSCK_OPT=-yf`).
- **Integration role**:
  - Encodes expected corruption-detection + repair behavior for first pass.
  - Validates that this fixture produces a “fixed with modifications” outcome, not clean/no-op.
- **Risks**:
  - Brittle to `e2fsck` message wording/order changes.
  - Tight coupling to exact numeric diagnostics and block accounting text.
- **Study notes**:
  - Focuses on messy inode metadata and ACL pointer corruption handling.
  - Also implicitly checks that post-repair summary counts are reconciled.

## `sources/base-system/e2fsprogs/tests/f_messy_inode/expect.2`

- **Purpose**: Golden output for the **second** `e2fsck` run after first-pass repairs.
- **Important symbols/config**:
  - Same five-pass structure, but no repair prompts/actions.
  - Final expectation: `Exit status is 0`.
- **Dependencies**:
  - Used as `EXP2` in `run_e2fsck`.
  - Produced by second invocation controlled by `SECOND_FSCK_OPT` (default `-yf`).
- **Integration role**:
  - Verifies idempotence/consistency: after repairs, filesystem should be clean.
- **Risks**:
  - Sensitive to output formatting/statistics drift (even when semantically correct).
- **Study notes**:
  - Pairing with `expect.1` tests the canonical “1 then 0” fsck regression pattern.

## `sources/base-system/e2fsprogs/tests/f_messy_inode/image.gz`

- **Purpose**: Compressed corrupted test filesystem used as the input artifact.
- **Important symbols/config**:
  - `gzip` file, compressed size `3823`, uncompressed `103424`.
  - Decompresses to `Linux rev 0.0 ext2 filesystem data`.
  - UUID in superblock is all zeros (`00000000-...`), matching first-pass “generate UUID” behavior.
- **Dependencies**:
  - Default `IMAGE=$test_dir/image.gz` in `run_e2fsck`.
  - Requires `gunzip`; decompressed into `$TMPFILE` before fsck runs.
- **Integration role**:
  - Source of deterministic corruption state exercised by `expect.1`/`expect.2`.
- **Risks**:
  - Binary fixture is opaque in code review; corruption intent is inferred from expected logs.
  - Potential portability differences if fsck heuristics/messages evolve.
- **Study notes**:
  - Legacy fixture (header timestamp 1995) but still central to regression coverage for inode/ACL corruption repair paths.

## `sources/base-system/e2fsprogs/tests/f_messy_inode/name`

- **Purpose**: Human-readable test description shown by harness.
- **Important symbols/config**:
  - Content: `bad file and directory acl pointers`.
- **Dependencies**:
  - Read by `tests/test_one.in` as `test_description`.
- **Integration role**:
  - Affects reporting (`<test_name>: <description>: ok/failed`), not fsck behavior.
- **Risks**:
  - Low technical risk; only impacts diagnosability/readability of test output.
- **Study notes**:
  - Description aligns with the specific corruption repaired in `expect.1` (`i_file_acl` / inode metadata issues).

