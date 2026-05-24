# Research: sources/base-system/e2fsprogs/tests/d_fallocate_bigalloc/expect.gz

Source group: `group-001584-8cf6f5959bf5`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/base-system/e2fsprogs/tests/d_fallocate_bigalloc/expect.gz`

**Purpose**
- Compressed golden output for the test; used as the authoritative expected log when `script` runs `cmp`/`diff`.

**Important symbols/configuration captured**
- Full run transcript includes:
  - `mke2fs` creation of a 64 MiB ext4 image (`65536` 1k blocks) with bigalloc.
  - Initial `fsck` clean pass (`Exit status is 0`).
  - `debugfs ex /<file>` extent layouts for files `a`, `sample`, `b8..b15`, `c24..c31`, `d`, `e`, `f`, `g8..g15`, `h24..h31`, `i`, `j`, `k`.
  - Final `fsck` reporting free-block-count fixes and `FILE SYSTEM WAS MODIFIED`, ending with `Exit status is 1`.

**Dependencies**
- Consumed by shell `gunzip` (or direct `expect` fallback path) in the test harness.

**Integration role**
- Validates exact allocator + extent-shape behavior under bigalloc fallocate patterns, not just pass/fail status.

**Risks**
- High brittleness across tool/version/platform changes due to exact textual and numeric expectations (block numbers, wording, fsck repair prompts).
- Compression hides diffs unless decompressed during investigation.

**Study notes**
- The expected log demonstrates both uninitialized (`Uninit`) and initialized extent outcomes and deliberately expects post-mutation fsck repairs.

---

## FILE: `sources/base-system/e2fsprogs/tests/d_fallocate_bigalloc/name`

**Purpose**
- Human-readable test description string: “fallocate sparse files and big files with bigalloc”.

**Important symbols/configuration**
- No logic; metadata only.

**Dependencies**
- Referenced by the surrounding test framework for reporting.

**Integration role**
- Provides concise intent labeling in test output and failure reports.

**Risks**
- Minimal; only risk is description drift if script behavior changes.

**Study notes**
- Matches script scope well: sparse ranges, partial clusters, and large fallocate patterns under bigalloc.

---

## FILE: `sources/base-system/e2fsprogs/tests/d_fallocate_bigalloc/script`

**Purpose**
- End-to-end regression test for ext4 bigalloc fallocate behavior using crafted extent maps, then verifying `debugfs ex` output and fsck outcomes against golden output.

**Important symbols/configuration**
- Key env/tools: `DEBUGFS_EXE`, `DEBUGFS`, `MKE2FS`, `FSCK`, `MKE2FS_CONFIG`, `TMPFILE`, `test_name`, `test_dir`, `cmd_dir/filter.sed`.
- Filesystem config (`$TMPFILE.conf`):
  - `cluster_size = 8192`, `blocksize = 1024`, `inode_size = 256`, `inode_ratio = 16384`.
  - `base_features` includes `extent`, `huge_file`, `64bit`, `uninit_bg`, etc., and disables journal (`^has_journal`).
- Creation command:
  - `mke2fs ... -b 1024 -O bigalloc -T ext4 $TMPFILE 65536`.
- Helper function `make_file(name,start,flag)`:
  - Seeds specific single-block mappings at logical 10/13/26/29 with optional `--uninit`, then sets inode block count and marks blocks in bitmap.
- Workload groups:
  - `a` basic fallocate.
  - `b*`,`c*` sparse start/end cases.
  - `d`,`e` mid-cluster/partial-cluster cases.
  - `f` large uninit expansion.
  - Repeated initialized variants `g*`,`h*`,`i`,`j`,`k`.
- Verification flow:
  - Run debugfs write script (`-w`) then inspect script (`ex /...`).
  - Run fsck before and after.
  - Normalize with `filter.sed`, compare with `expect(.gz)` via `cmp`, emit `.ok` or `.failed`.

**Dependencies**
- External binaries: `debugfs`, `mke2fs`, `fsck`, `gunzip`, `sed`, `cmp`, `diff`.
- Shared test harness variables and common filter script.

**Integration role**
- Acts as a high-signal allocator regression: asserts extent-tree structure and fsck accounting effects for bigalloc + fallocate edge patterns.

**Risks**
- Golden-output fragility across e2fsprogs/fsck message changes.
- Hardcoded physical-block layout assumptions may vary with allocator policy changes.
- Skip behavior when `debugfs` missing can hide regressions in reduced environments.

**Study notes**
- This test is stronger than a simple fsck exit check: it validates exact extent topology transitions (including `Uninit` flags and split patterns) under many offset/length combinations.

