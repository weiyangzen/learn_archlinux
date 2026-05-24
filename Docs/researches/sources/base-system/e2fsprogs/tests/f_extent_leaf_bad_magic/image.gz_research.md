# Research: sources/base-system/e2fsprogs/tests/f_extent_leaf_bad_magic/image.gz

Source group: `group-001695-9bde56375f94`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: [sources/base-system/e2fsprogs/tests/f_extent_leaf_bad_magic/expect.1](/home/sansha/Github/learn_archlinux/sources/base-system/e2fsprogs/tests/f_extent_leaf_bad_magic/expect.1)
- Purpose: Golden output for first `e2fsck` pass on a deliberately corrupted ext4 image (metadata checksum scenario). It verifies detection and repair behavior.
- Important symbols/configuration:
  - `Inode 12 has an invalid extent node (blk 1604, lblk 0)` identifies the targeted corruption.
  - `extent tree (at level 1) could be shorter. Optimize? yes` confirms extent-tree compaction is expected.
  - `i_blocks is 18, should be 0` expects inode block accounting repair.
  - Block bitmap and free-block-count corrections (`949` vs `958`) confirm allocator metadata reconciliation.
  - `Exit status is 1` matches “errors found and corrected” semantics for pass 1.
- Dependencies:
  - Compared by [`run_e2fsck`](/home/sansha/Github/learn_archlinux/sources/base-system/e2fsprogs/tests/run_e2fsck) against real command output after filtering.
  - Depends on stable `e2fsck` messaging/order and `filter.sed` normalization.
- Integration role: Primary regression oracle for corruption-fix path; if repair logic or diagnostics change, this file is where failures surface first.
- Risks:
  - Highly text-fragile (prompt wording/order, block lists, counts).
  - Algorithmic improvements in extent optimization may legitimately change expected lines.
- Study notes:
  - This fixture targets extent-leaf magic corruption but validates secondary fallout fixes (bitmap/count sync), not only the immediate inode defect.

## FILE: [sources/base-system/e2fsprogs/tests/f_extent_leaf_bad_magic/expect.2](/home/sansha/Github/learn_archlinux/sources/base-system/e2fsprogs/tests/f_extent_leaf_bad_magic/expect.2)
- Purpose: Golden output for second `e2fsck` pass after repairs; verifies filesystem is clean and idempotent.
- Important symbols/configuration:
  - Only pass banners and final summary remain; no repair prompts.
  - `Exit status is 0` confirms no remaining errors.
- Dependencies:
  - Produced by second invocation in [`run_e2fsck`](/home/sansha/Github/learn_archlinux/sources/base-system/e2fsprogs/tests/run_e2fsck) (`SECOND_FSCK_OPT`, default `-yf`).
- Integration role: Guards against partial/incomplete repair in pass 1.
- Risks:
  - Any persistent warning/new check output can break exact comparison even if filesystem is functionally healthy.
- Study notes:
  - The pass1/pass2 pair encodes the standard e2fsprogs regression contract described in [`README`](/home/sansha/Github/learn_archlinux/sources/base-system/e2fsprogs/tests/README): first run fixes, second run clean.

## FILE: [sources/base-system/e2fsprogs/tests/f_extent_leaf_bad_magic/image.gz](/home/sansha/Github/learn_archlinux/sources/base-system/e2fsprogs/tests/f_extent_leaf_bad_magic/image.gz)
- Purpose: Compressed corrupted filesystem seed used as test input.
- Important symbols/configuration:
  - Gzip file; uncompressed size is `2,097,152` bytes (2 MiB).
  - Test summaries report `1090/2048 blocks`, consistent with a small fixed-size fixture image.
- Dependencies:
  - Decompressed by `gunzip` in [`run_e2fsck`](/home/sansha/Github/learn_archlinux/sources/base-system/e2fsprogs/tests/run_e2fsck) into `$TMPFILE`, then checked by `$FSCK`.
- Integration role: Canonical repro artifact for the specific extent-leaf bad-magic corruption under `metadata_csum` conditions.
- Risks:
  - Binary fixture is opaque in review; corruption intent must be inferred from expected logs/name.
  - Replacing/regenerating image without synchronized `expect.*` updates will fail test diffs.
- Study notes:
  - Best understood together with `expect.1` deltas and sibling fixtures (`f_extent_int_bad_magic`, `f_extent_leaf_bad_csum`) to isolate what is unique to “bad magic in leaf extent”.

## FILE: [sources/base-system/e2fsprogs/tests/f_extent_leaf_bad_magic/name](/home/sansha/Github/learn_archlinux/sources/base-system/e2fsprogs/tests/f_extent_leaf_bad_magic/name)
- Purpose: Human-readable test description shown by test harness.
- Important symbols/configuration:
  - Text: `bad magic number in leaf extent (metadata_csum)`.
  - Encodes both failure class (extent leaf magic) and feature context (`metadata_csum`).
- Dependencies:
  - Read by [`test_one.in`](/home/sansha/Github/learn_archlinux/sources/base-system/e2fsprogs/tests/test_one.in) for reporting (`test_name: description`).
- Integration role: Improves diagnostics in large batch runs; ties fixture intent to observed failure.
- Risks:
  - If description drifts from actual fixture content, triage quality drops.
- Study notes:
  - Naming convention aligns with neighboring corruption tests, which helps quickly map failures to metadata-csum/extent subareas.

