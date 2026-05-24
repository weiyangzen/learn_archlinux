# Research: sources/base-system/e2fsprogs/tests/f_illibitmap/image.gz

Source group: `group-001721-d6b3800b2d20`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: [sources/base-system/e2fsprogs/tests/f_illibitmap/expect.1](/home/sansha/Github/learn_archlinux/sources/base-system/e2fsprogs/tests/f_illibitmap/expect.1)
- Purpose: First `e2fsck` pass golden output for a corrupted ext2/3/4 image where group 0 inode bitmap is invalid/out-of-group.
- Important symbols/configuration: `bad block for inode bitmap`, inode bitmap at `(block 4000)`, relocation target `to 4`, backup-descriptor hint `-b 8193`, bitmap fix delta `+(1--11)`, `FILE SYSTEM WAS MODIFIED`, `Exit status is 1`.
- Dependencies: Produced/checked by the e2fsprogs test harness (`test_one` -> default `f_script` -> `run_e2fsck`), using `e2fsck` plus output normalization via `filter.sed`.
- Integration role: Validates repair behavior (relocation + bitmap/padding fixes) and that first run is non-clean due to modifications.
- Risks: Output is text-fragile; message wording/order, prompt text, or status-code policy changes can fail test even if behavior is acceptable.
- Study notes: This fixture encodes both structural repair and expected operator prompts (`Relocate? yes`, `Fix? yes`), so it’s a behavior contract, not just a pass/fail marker.

## FILE: [sources/base-system/e2fsprogs/tests/f_illibitmap/expect.2](/home/sansha/Github/learn_archlinux/sources/base-system/e2fsprogs/tests/f_illibitmap/expect.2)
- Purpose: Second `e2fsck` pass golden output after repairs from pass 1.
- Important symbols/configuration: Clean 5-pass check, same final usage stats (`11/32 files`, `22/100 blocks`), `Exit status is 0`.
- Dependencies: Same harness path as `expect.1`; compared as `OUT2` vs `expect.2` in `run_e2fsck`.
- Integration role: Idempotency check: after first repair run, filesystem should be clean with no further fixes.
- Risks: Any legitimate change in checker verbosity/pass ordering may require fixture refresh.
- Study notes: Pairing `expect.1` (status 1) and `expect.2` (status 0) is the core regression pattern for fix-then-clean semantics.

## FILE: [sources/base-system/e2fsprogs/tests/f_illibitmap/image.gz](/home/sansha/Github/learn_archlinux/sources/base-system/e2fsprogs/tests/f_illibitmap/image.gz)
- Purpose: Compressed filesystem test image that reproduces the illegal inode bitmap condition.
- Important symbols/configuration: Gzip payload named `image`; compressed size `360` bytes; uncompressed size `103424` bytes (from `gzip -l`); gzip mtime preserved as `Fri Aug 11 12:19:57 1995`.
- Dependencies: Decompressed by `run_e2fsck` into temp file before running `e2fsck`.
- Integration role: Primary binary fixture driving both expected transcripts.
- Risks: Binary fixture opacity; corruption or accidental regeneration can silently change behavior surface and invalidate expectations.
- Study notes: If investigation is needed, decompress and inspect superblock/group descriptors to confirm why inode bitmap lands outside group.

## FILE: [sources/base-system/e2fsprogs/tests/f_illibitmap/name](/home/sansha/Github/learn_archlinux/sources/base-system/e2fsprogs/tests/f_illibitmap/name)
- Purpose: Human-readable test description string.
- Important symbols/configuration: Content is `illegal inode bitmap`.
- Dependencies: Read by `test_one` for result-line labeling.
- Integration role: Improves test output readability; no behavioral effect on fsck execution.
- Risks: Minimal; only impacts reporting text.
- Study notes: Keep concise and stable since it appears in test status logs (`<test_name>: <description>: ok/failed`).

