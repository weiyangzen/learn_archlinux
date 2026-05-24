# Research: sources/base-system/e2fsprogs/tests/d_punch_bigalloc/script

Source group: `group-001589-fc8d6b269033`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/base-system/e2fsprogs/tests/d_punch_bigalloc/expect`

**Purpose**  
Golden output for the `d_punch_bigalloc` regression test. It captures the exact `mke2fs`/`e2fsck`/`debugfs ex` behavior before and after punching holes in bigalloc ext4 files.

**Important symbols/configuration reflected**  
- Filesystem geometry: `65536` 1k blocks, `4096` inodes, bigalloc cluster behavior implied by extent layouts.
- `debugfs ex /<file>` extent dumps for patterns: fully punched (`a`), prefix/suffix punched (`b*`,`c*`), middle punched (`d`,`e`), very large sparse map (`f`).
- Second `fsck -fy` pass reports:
  - extent tree shortening opportunities (`Inode ... could be shorter. Optimize? yes`)
  - free block count mismatches, then fixes
  - filesystem modified, exit status `1`.

**Dependencies**  
Depends on deterministic output formatting from `debugfs`, `e2fsck`, and the test filter (`filter.sed`) to keep comparison stable.

**Integration role**  
Used by `cmp`/`diff` in the test script to decide pass/fail. Any real behavior change in extent optimization/accounting will surface here first.

**Risks**  
- Highly version-sensitive output (inode numbering, extent formatting, block accounting) can cause noisy failures.
- Interactive-fix text (`Fix? yes`, `Optimize? yes`) is brittle if fsck messaging changes.

**Study notes**  
- This test is not “clean fsck = 0”; it intentionally expects post-mutation fixes and final status `1`.
- Extent dumps emphasize uninitialized extents and fragmentation/coalescing behavior after punch operations.

---

## `sources/base-system/e2fsprogs/tests/d_punch_bigalloc/name`

**Purpose**  
Human-readable test title: `punch sparse files and big files with bigalloc`.

**Important symbols/configuration**  
No logic; metadata only.

**Dependencies**  
Consumed by harness variables (`test_description`) for status lines.

**Integration role**  
Improves test report readability and failure triage.

**Risks**  
Low; only affects labeling, not test semantics.

**Study notes**  
Name aligns with script coverage: sparse hole punching patterns plus one large-file edge case.

---

## `sources/base-system/e2fsprogs/tests/d_punch_bigalloc/script`

**Purpose**  
Builds a bigalloc ext4 image, creates multiple hole-punched files via `debugfs`, runs fsck before/after mutation, captures extent maps, filters output, and compares against `expect`.

**Important symbols/configuration**  
- Early skip if `debugfs` unavailable.
- `FSCK_OPT=-fy` and explicit `-N test_filesys` labeling.
- Custom `mke2fs` config:
  - `cluster_size = 8192`
  - `blocksize = 1024`
  - ext4 features include `extent`, `64bit`, `uninit_bg`, `flex_bg`, `huge_file`, `dir_index`, etc., with `^has_journal`.
- Image creation: `$MKE2FS ... -O bigalloc -T ext4 $TMPFILE 65536`.
- `make_file()` emits `write`, `fallocate`, and several `punch` calls to create repeatable hole patterns.
- Pattern groups:
  - `a`: fully punched small file.
  - `sample`, `b8..b15`, `c24..c31`, `d`, `e`: targeted prefix/suffix/middle hole patterns.
  - `f`: large sparse-file path using low-level debugfs inode/extent commands (`sif`, `eo`, `set_bmap`, `setb`, `fallocate`, `punch`).
- Output normalization: `sed -f $cmd_dir/filter.sed`.
- Verdict: `cmp -s $OUT $EXP`, else emit `.failed` diff.

**Dependencies**  
`mke2fs`, `e2fsck`, `debugfs`, `gunzip`, `sed`, `cmp`, `diff`, plus harness vars (`$TMPFILE`, `$test_dir`, `$cmd_dir`, `$DIFF_OPTS`, etc.).

**Integration role**  
Regression guard for interaction between bigalloc cluster allocation, hole punching, extent-tree optimization, and fsck block accounting repair.

**Risks**  
- Possible variable bug: `gunzip ... > $EXP1` while `EXP=$test_name.tmp`; if `EXP1` is unset, expected-file handling may break.
- `make_file` arguments `start`/`flag` are accepted but unused in function body, which can mislead maintainers.
- Output remains sensitive to tool-version text changes despite filtering.

**Study notes**  
- The test intentionally exercises both high-level (`fallocate`/`punch`) and low-level debugfs extent editing.
- Final expected fsck status is non-zero after repairs, so harness logic must treat `expect` comparison as source of truth rather than exit code alone.

