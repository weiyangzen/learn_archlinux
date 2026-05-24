# Research: sources/base-system/e2fsprogs/tests/r_expand_full/script

Source group: `group-001912-f4f57965e864`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/base-system/e2fsprogs/tests/r_expand_full/expect`

- **Purpose**
  - Golden output for the `r_expand_full` regression test, validating that `resize2fs` can expand an *initially full* ext4 filesystem and keep metadata/layout consistent.
- **Important symbols / configuration encoded in output**
  - Initial FS size: `786432` 1k blocks; expanded to `3145728` 1k blocks (4x growth).
  - Shows superblock backup locations and pre/post group metadata table (`group:block:super:gdt:bbitmap:ibitmap:itable`).
  - Records `e2fsck` 5-pass checks before and after resize, both ending with `Exit status is 0`.
- **Dependencies implied**
  - Output format stability from `mke2fs`, `resize2fs`, `dumpe2fs -g`, and `e2fsck`.
  - Test harness normalization (path and host-specific noise filtered elsewhere) must keep this deterministic.
- **Integration role**
  - Acts as the exact comparator target for `cmp` in the script after filtering; any behavioral or formatting delta fails test.
  - Validates both functional success and specific metadata relocation patterns (not just exit code).
- **Risks**
  - Very brittle to benign textual changes in tool output formatting/order.
  - Metadata diff is huge; small meaningful regressions can be hard to spot in review noise.
  - Assumes specific allocator/layout behavior that may vary if defaults/features evolve.
- **Study notes**
  - Key signal: GDT ranges in sparse-super groups expand significantly after resize; new groups `96..383` appear.
  - Sparse super behavior visible: only selected groups have real super/GDT, others use `-1`.
  - Good file to understand expected ext4 group descriptor growth under full-filesystem expansion pressure.

### `sources/base-system/e2fsprogs/tests/r_expand_full/name`

- **Purpose**
  - Human-readable test description: “expand a totally full filesystem”.
- **Important symbols / configuration**
  - None; single-line label consumed by test framework for reporting.
- **Dependencies**
  - Test harness conventions that map `name` file content to `$test_description`.
- **Integration role**
  - Appears in pass/fail/skip messages, improving diagnostics in suite output.
- **Risks**
  - Minimal; only risk is misleading wording if scenario drifts from implementation.
- **Study notes**
  - Confirms intent focus is *fullness stress case*, not generic resize coverage.

### `sources/base-system/e2fsprogs/tests/r_expand_full/script`

- **Purpose**
  - End-to-end shell test: build a deliberately full ext4 image, force file growth, run `resize2fs`, verify metadata and fsck cleanliness against expected transcript.
- **Important symbols / configuration**
  - Tool gates: requires executable `$RESIZE2FS_EXE` and `$DEBUGFS_EXE`.
  - `FSCK_OPT=-fn`: non-destructive fsck check.
  - Dynamic `mke2fs` profile `ext4h`:
    - Features include journal/extents/huge_file/uninit_bg/sparse_super, explicitly disables `resize_inode`, `meta_bg`, `flex_bg`.
    - `blocksize=1024`, `inode_size=256`.
    - Hugefile generation enabled with `hugefiles_slack=0`, `hugefiles_size=1M`, `zero_hugefiles=false` to fill space.
  - Darwin guard: skips due to HFS+ sparse-file limitation.
  - Expansion trigger: `dd ... seek=3221225471` (extends backing file to ~3 GiB minus 1 byte), then `resize2fs -f`.
  - Metadata capture/diff: `dumpe2fs -g` before/after, `diff -u | tail -n +3`.
  - Output normalization: `filter.sed`, tmpfile-to-`test.img` substitution, remove `test_filesys:` noise.
- **Dependencies**
  - Runtime tools: `mke2fs`, `resize2fs`, `debugfs` (gate), `dumpe2fs`, `e2fsck` (`$FSCK`), `dd`, `diff`, `sed`, `cmp`, `uname`.
  - Harness env vars: `$TMPFILE`, `$test_name`, `$test_dir`, `$cmd_dir`, `$DIFF_OPTS`, etc.
- **Integration role**
  - Canonical regression for resize correctness when no free blocks exist pre-growth.
  - Produces `.ok` marker on success or `.failed` diff artifact on mismatch for suite triage.
- **Risks**
  - Platform/filesystem assumptions (sparse file behavior, block semantics) can cause non-portable failures.
  - Strong dependence on deterministic `dumpe2fs -g` output format/content.
  - Feature set pinning (`^meta_bg`, `^flex_bg`) is intentional but narrows coverage of modern ext4 layout variants.
- **Study notes**
  - Test design is clever: uses hugefiles to force fullness, then external file growth + in-place resize to stress descriptor/table relocation.
  - `debugfs` is required but not directly invoked; likely a legacy/global dependency check in this test family.
  - For debugging failures, inspect `$OUT.before/$OUT.after` diffs first, then confirm whether mismatch is semantic or formatting drift.

