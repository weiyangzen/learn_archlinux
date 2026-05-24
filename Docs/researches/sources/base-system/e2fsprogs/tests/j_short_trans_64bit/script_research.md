# Research: sources/base-system/e2fsprogs/tests/j_short_trans_64bit/script

Source group: `group-001858-f473d17505d6`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/base-system/e2fsprogs/tests/j_short_trans_64bit/expect`

- **Purpose**: Golden output for a regression test that validates journal replay/fsck behavior after intentionally corrupting bitmap blocks on a 64-bit ext4 filesystem with a journal.
- **Important signals**:
  - Initial clean `fsck` exits `0`.
  - Journal feature transition shown as `(none)` then `journal_64bit` after debugfs journal write sequence.
  - `debugfs logdump -c` shows one short transaction (`descriptor` then `commit`) and journal end.
  - Recovery `fsck` reports bitmap/inode bitmap/padding fixes and exits `1` with “FILE SYSTEM WAS MODIFIED”.
- **Integration role**: Used by test harness `cmp` against filtered runtime output to decide pass/fail.
- **Risks / fragility**:
  - Highly output-format-sensitive (tool wording/order changes can break test).
  - Depends on deterministic block numbers/ranges for this image geometry.
- **Study notes**: This file encodes the expected lifecycle: create fs → clean check → inject journal transaction that zeroes bitmap blocks → replay/recovery modifies metadata.

## `sources/base-system/e2fsprogs/tests/j_short_trans_64bit/name`

- **Purpose**: Human-readable test description string: “transaction nuking the bitmaps on 64bit”.
- **Integration role**: Printed in harness status lines (`ok`/`failed`) and artifacts naming context.
- **Study notes**: Confirms test intent is specifically bitmap destruction via transaction on 64-bit journal path.

## `sources/base-system/e2fsprogs/tests/j_short_trans_64bit/script`

- **Purpose**: End-to-end test driver that creates a 64-bit ext4 image, verifies baseline health, corrupts bitmap blocks through journaled debugfs operations, then verifies fsck recovery output against `expect`.
- **Important symbols/configuration**:
  - `MKE2FS ... -b 4096 -O 64bit,has_journal -T ext4 ... 65536`
  - `FSCK_OPT=-fy`, `FSCK -fy -N test_filesys`
  - Bitmap extraction: `dumpe2fs | grep 'bitmap at' | sed ... | tr '\n' ','`
  - Debugfs command file:
    - `jo` (open journal transaction)
    - `jw -b $bitmaps /dev/zero` (write zeros to bitmap blocks)
    - `jc` (commit)
  - Optional artifact capture: `JOURNAL_DUMP_DIR`.
  - Normalization: `sed -f $cmd_dir/filter.sed`.
- **Dependencies**:
  - Binaries/env: `debugfs`, `mke2fs`, `e2fsck`, `dumpe2fs`, `gunzip`, `sed`, `cmp`, `diff`.
  - Harness variables: `$test_name`, `$test_description`, `$test_dir`, `$cmd_dir`, `$TMPFILE`, etc.
- **Integration role**: Standard e2fsprogs test-case script pattern; emits `.ok` or `.failed` and diff artifact for CI/regression detection.
- **Risks / edge cases**:
  - If `debugfs` missing, test is skipped (coverage gap on minimal systems).
  - Output matching is brittle against upstream message changes.
  - Potential typo/ambiguity: decompress branch writes to `$EXP1` while compare target is `$EXP`; correctness depends on external harness variable definitions.
  - Parsing `dumpe2fs` text with regex may break if output format changes.
- **Study notes**: Core mechanism is deliberate metadata damage *through the journal* to exercise replay + fsck fixup path, specifically ensuring 64-bit journal feature handling remains correct.

