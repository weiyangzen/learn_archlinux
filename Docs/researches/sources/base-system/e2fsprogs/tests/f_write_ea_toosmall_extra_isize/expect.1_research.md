# Research: sources/base-system/e2fsprogs/tests/f_write_ea_toosmall_extra_isize/expect.1

Source group: `group-001815-0c5e51444336`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE: [sources/base-system/e2fsprogs/tests/f_write_ea_toosmall_extra_isize/expect.1](/home/sansha/Github/learn_archlinux/sources/base-system/e2fsprogs/tests/f_write_ea_toosmall_extra_isize/expect.1)
- Purpose: Golden output for the first `e2fsck` pass on a deliberately corrupted image; verifies repair behavior and expected non-zero exit (`1`).
- Important symbols/configuration: `INLINE_DATA_FL`, invalid `i_extra_size` value `(1)`, inode `12`, root inode `2`, five fsck pass markers, `Exit status is 1`.
- Dependencies: Consumed by the default `f_*` harness (`defaults/f_script` -> `run_e2fsck`), compared via `cmp/diff` after `filter.sed` normalization.
- Integration role: Encodes regression expectations that fsck both detects and fixes xattr/inline-data-related inode corruption plus secondary accounting fallout (bitmap/refcount/dir count fixes).
- Risks: Fragile against wording/order changes in `e2fsck` messages; strict text match means benign output drift can fail tests.
- Study notes: Compared with sibling tests, this case isolates the “too small but non-zero `i_extra_size`” path (`1` vs `0` and `126` in adjacent cases).

### FILE: [sources/base-system/e2fsprogs/tests/f_write_ea_toosmall_extra_isize/expect.2](/home/sansha/Github/learn_archlinux/sources/base-system/e2fsprogs/tests/f_write_ea_toosmall_extra_isize/expect.2)
- Purpose: Golden output for second fsck pass; verifies post-repair cleanliness.
- Important symbols/configuration: Five pass headers with no fixes, `Exit status is 0`.
- Dependencies: Same harness path as `expect.1`; used as second-pass comparator (`OUT2` vs `EXP2`).
- Integration role: Confirms idempotence/consistency after first-pass modifications.
- Risks: Also text-brittle to formatting changes, though lower churn because it contains minimal diagnostics.
- Study notes: Matches the common two-pass regression contract documented in `tests/README` (`1` then `0` for corrupted images).

### FILE: [sources/base-system/e2fsprogs/tests/f_write_ea_toosmall_extra_isize/image.gz](/home/sansha/Github/learn_archlinux/sources/base-system/e2fsprogs/tests/f_write_ea_toosmall_extra_isize/image.gz)
- Purpose: Compressed fixture filesystem that triggers the target corruption scenario.
- Important symbols/configuration: Gzip payload, original size `2097152` bytes (~2 MiB); `file` identifies ext2 rev1 FS with features including `extents`, `64bit`, `large files`, `huge files`.
- Dependencies: Decompressed by `run_e2fsck` into a temp file before invoking test-built `../e2fsck/e2fsck`.
- Integration role: Input corpus for regression of xattr write behavior when inode extra-size metadata is invalidly small.
- Risks: Binary fixture is opaque in review; corruption intent is inferred from expected logs rather than self-documenting metadata in this repo slice.
- Study notes: Local environment lacked `dumpe2fs/debugfs`, so deeper inode-level inspection was not available here.

### FILE: [sources/base-system/e2fsprogs/tests/f_write_ea_toosmall_extra_isize/name](/home/sansha/Github/learn_archlinux/sources/base-system/e2fsprogs/tests/f_write_ea_toosmall_extra_isize/name)
- Purpose: Human-readable test description: “write EA when i_extra_size is too small”.
- Important symbols/configuration: Single-line descriptor consumed by `test_one` to label pass/fail output.
- Dependencies: Read by `tests/test_one.in` if present (`test_description=\`cat $test_dir/name\``).
- Integration role: Improves diagnostics/reporting without affecting test mechanics.
- Risks: Minimal; only reporting clarity is impacted if edited.
- Study notes: Naming aligns with sibling cases `no_extra_isize` and `toobig_extra_isize`, indicating a small matrix around `i_extra_size` boundary handling.

