# Research: sources/base-system/e2fsprogs/tests/f_badroot/expect.1

Source group: `group-001620-73d5f5464f9b`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE: `sources/base-system/e2fsprogs/tests/f_badroot/expect.1`
- **Purpose:** Golden output for the first `e2fsck` pass on a deliberately corrupted filesystem image where root inode metadata is wrong.
- **Important symbols/configuration:** Shows `e2fsck` auto-fix prompts answered `yes` (driven by `-y`), key inode IDs (`2`, `11`, `12`), `/lost+found` creation, and final `Exit status is 1` (filesystem modified). Includes normalized device label `test_filesys`.
- **Dependencies:** Consumed by the default `f_` test harness (`tests/defaults/f_script` -> `tests/run_e2fsck`), compared with first-pass log (`OUT1` vs `EXP1`), with output filtered by `tests/filter.sed`.
- **Integration role:** Encodes expected repair behavior for pass 1; confirms specific repair sequence and resulting accounting (`13/32 files`, `24/100 blocks`).
- **Risks:** Fragile to message-text changes across `e2fsck` versions; inode-specific wording/order could drift even when behavior is acceptable.
- **Study notes:** Good reference for understanding how `e2fsck` recovers a non-directory root inode and reconnects unlinked objects via `/lost+found`.

### FILE: `sources/base-system/e2fsprogs/tests/f_badroot/expect.2`
- **Purpose:** Golden output for second `e2fsck` pass after repairs from pass 1.
- **Important symbols/configuration:** Contains only clean pass summaries and `Exit status is 0`, indicating no further fixes required.
- **Dependencies:** Compared as `OUT2` vs `EXP2` by `tests/run_e2fsck` when `ONE_PASS_ONLY` is not set.
- **Integration role:** Validates idempotence: once repaired, re-running `e2fsck` should be clean.
- **Risks:** Any additional warning text introduced by newer tooling may cause false test failures.
- **Study notes:** Pair with `expect.1` to read the test as a two-phase contract: “repair then verify clean.”

### FILE: `sources/base-system/e2fsprogs/tests/f_badroot/image.gz`
- **Purpose:** Compressed fixture image that reproduces the bad-root corruption scenario.
- **Important symbols/configuration:** Gzip member name `image`; compressed size `479` bytes; uncompressed size `103424` bytes (`gzip -l`).
- **Dependencies:** Decompressed by harness (`gunzip < $IMAGE > $TMPFILE` in `tests/run_e2fsck`) before running `e2fsck`.
- **Integration role:** Primary test input driving both expected outputs.
- **Risks:** Binary fixture is opaque and hard to review; corruption intent is inferred from expected logs. No local `mkimage.sh` in this directory, so regeneration path is not documented here.
- **Study notes:** If behavior diverges, inspect the decompressed image with `debugfs`/`dumpe2fs` to confirm inode/root-state assumptions.

### FILE: `sources/base-system/e2fsprogs/tests/f_badroot/name`
- **Purpose:** Human-readable test description string: `file in root directory inode`.
- **Important symbols/configuration:** Loaded by `tests/test_one.in` into `test_description` when present.
- **Dependencies:** Used only by test runner output formatting (`<test_name>: <test_description>: ok/failed`).
- **Integration role:** Metadata for readability in batch test runs and failure reports.
- **Risks:** Descriptive text is brief and slightly ambiguous; does not fully describe “root inode is not a directory” corruption seen in `expect.1`.
- **Study notes:** Helpful for quick scanning, but technical truth lives in `expect.*` and the fixture image.

