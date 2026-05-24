# Research: sources/base-system/e2fsprogs/tests/f_ea_inode_spurious_flag_dir/expect.2

Source group: `group-001674-f5316b7d34a4`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE: `sources/base-system/e2fsprogs/tests/f_ea_inode_spurious_flag_dir/expect.1`

- **Purpose:** Golden output for the first `e2fsck` pass on a deliberately corrupted FS image.
- **Important symbols/configuration:** `ea_inode` flag diagnostic on inode 2 (`not a regular file`), `Clear flag? yes`, 5 fsck pass banners, `FILE SYSTEM WAS MODIFIED`, `Exit status is 1`.
- **Dependencies:** Consumed by `tests/run_e2fsck` (via `EXP1`) and compared with filtered runtime output; depends on stable `e2fsck` messaging and `filter.sed` normalization.
- **Integration role:** Verifies detection + repair behavior for a directory inode incorrectly carrying the extended-attribute-inode flag.
- **Risks:** Text-exact matching is brittle across fsck output wording changes; inode/block count lines can change if fixture image changes.
- **Study notes:** This file encodes the expected “repair happened” state transition for pass 1.

### FILE: `sources/base-system/e2fsprogs/tests/f_ea_inode_spurious_flag_dir/expect.2`

- **Purpose:** Golden output for the second `e2fsck` pass after repair.
- **Important symbols/configuration:** Same 5 pass banners, no error prompt, no “modified” banner, `Exit status is 0`.
- **Dependencies:** Used as `EXP2` in `run_e2fsck`; second invocation uses `SECOND_FSCK_OPT` (default `-yf`).
- **Integration role:** Confirms post-repair idempotency/cleanliness: first pass fixes, second pass finds no remaining inconsistencies.
- **Risks:** Sensitive to incidental output drift and filesystem summary count changes.
- **Study notes:** Pairing `expect.1`=`1` and `expect.2`=`0` matches the documented regression harness contract.

### FILE: `sources/base-system/e2fsprogs/tests/f_ea_inode_spurious_flag_dir/image.gz`

- **Purpose:** Compressed filesystem fixture containing the spurious `ea_inode`-on-directory corruption.
- **Important symbols/configuration:** Default input image for `run_e2fsck` (`IMAGE=$test_dir/image.gz`); gunzipped to temp FS before checks.
- **Dependencies:** Requires gzip decompression in harness (`gunzip < $IMAGE > $TMPFILE` unless `SKIP_GUNZIP=true`); consumed by `e2fsck`.
- **Integration role:** Provides deterministic binary state that triggers the exact repair path asserted by `expect.1`/`expect.2`.
- **Risks:** Binary fixture opacity makes review hard; corruption can be unintentionally altered during regeneration; compressed artifact can hide provenance.
- **Study notes:** Local inspection shows gzip payload expands to a 1 MiB ext-family filesystem image with extents/64bit/large-file features.

### FILE: `sources/base-system/e2fsprogs/tests/f_ea_inode_spurious_flag_dir/name`

- **Purpose:** Human-readable test description string.
- **Important symbols/configuration:** `ea inode flag set on a directory`.
- **Dependencies:** Read by `tests/test_one.in` and included in pass/fail status line.
- **Integration role:** Labels test intent in logs and summary output; improves triage when many regression tests run.
- **Risks:** If stale/misaligned with fixture behavior, it misleads debugging but does not affect pass/fail logic.
- **Study notes:** Keep this synced with the corruption scenario when updating image/expect files.

