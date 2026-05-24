# Research: sources/base-system/e2fsprogs/tests/d_fallocate_blkmap/expect

Source group: `group-001585-47e9a571d7e1`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/base-system/e2fsprogs/tests/d_fallocate_blkmap/expect`
- **Purpose**: Golden output for the `d_fallocate_blkmap` regression test. It captures expected `mke2fs`, `e2fsck`, and `debugfs stat` behavior when `fallocate` is run on an ext4 image with **extents disabled** (block-map path).
- **Important symbols/config reflected in output**:
  - 1KiB block filesystem, 65536 blocks, 4096 inodes.
  - File `/a` ends at 40KiB with mixed direct + indirect mappings (`bmap[2]` forced).
  - File `/b` is large (10,240,000 bytes) and exercises heavy indirect/double-indirect block mapping (`TOTAL: 10041` blocks including metadata blocks).
  - Second `fsck` exits with status `1` and reports/fixes free-block count mismatches.
- **Dependencies implied**: output format stability of `mke2fs`, `e2fsck`, `debugfs`; test harness filtering (`filter.sed`) to normalize volatile lines.
- **Integration role**: authoritative comparator target (`cmp`/`diff`) used to decide pass/fail for this test case.
- **Risks**:
  - Fragile to tool output wording/order changes.
  - Encodes exact block numbers, so allocator behavior changes can cause non-semantic failures.
- **Study notes**:
  - This test intentionally expects filesystem metadata inconsistency after manual inode/block-map manipulation + `fallocate`, then expects `fsck -fy` to repair it.
  - Good specimen for understanding legacy ext4 non-extent allocation paths.

### `sources/base-system/e2fsprogs/tests/d_fallocate_blkmap/name`
- **Purpose**: Human-readable test description string: “fallocate sparse files and big files on a blockmap fs”.
- **Important symbols/config**: none beyond the concise scenario label.
- **Dependencies**: consumed by test harness as `$test_description`.
- **Integration role**: improves reporting clarity in `ok/failed/skipped` lines.
- **Risks**: minimal; drift only if scenario changes but name is not updated.
- **Study notes**: confirms scope is blockmap-specific (not extent-based) sparse/large-file fallocate behavior.

### `sources/base-system/e2fsprogs/tests/d_fallocate_blkmap/script`
- **Purpose**: End-to-end test driver that creates a custom ext4 image (without extents), mutates inode/block mappings via `debugfs`, runs `fallocate`, validates via `debugfs stat`, then checks/compares `fsck` results against `expect`.
- **Important symbols/configuration**:
  - `FSCK_OPT=-fy`, output files: `$OUT`, `$OUT.new`, expected file `$EXP`.
  - Custom `mke2fs` config disables `has_journal`, `extent`, `64bit`; sets `blocksize=1024`, `inode_size=256`.
  - `debugfs` commands:
    - `/a`: force `bmap[2]=8000`, `size=40960`, `i_blocks=2`, `fallocate /a 0 39`.
    - `/b`: force `bmap[0]=10000`, `size=10240000`, `i_blocks=2`, `fallocate /b 0 9999`.
  - Post-processing with `filter.sed` and compare via `cmp -s`.
- **Dependencies**:
  - Executables/env: `DEBUGFS_EXE`, `DEBUGFS`, `MKE2FS`, `FSCK`, `gunzip`, `sed`, `cmp`, `diff`.
  - Harness variables: `test_name`, `test_description`, `test_dir`, `cmd_dir`, `TMPFILE`, `DIFF_OPTS`.
- **Integration role**: regression guard for blockmap `fallocate` behavior and `fsck` repair semantics; part of e2fsprogs test suite automation.
- **Risks / issues visible in script**:
  - `gunzip < ... > $EXP1` appears inconsistent (likely intended `$EXP`); if `$EXP1` is unset, expected-file handling can break when `expect.gz` exists.
  - `base=5000` is unused.
  - Very sensitive to exact allocator/layout outcomes and textual tool output.
- **Study notes**:
  - The test deliberately sets inconsistent inode metadata (`i_blocks=2`) before `fallocate` to stress correction paths.
  - Using `-N test_filesys` in fsck gives stable naming in output, aiding deterministic comparison.

