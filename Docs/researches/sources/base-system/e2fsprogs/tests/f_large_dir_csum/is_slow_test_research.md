# Research: sources/base-system/e2fsprogs/tests/f_large_dir_csum/is_slow_test

Source group: `group-001742-911c72b15a5f`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE: `sources/base-system/e2fsprogs/tests/f_large_dir_csum/expect`
- **Purpose**: Golden output for this regression test; validates exact `mke2fs`/`e2fsck` behavior and messages.
- **Important observed checks**:
  - Filesystem creation warning about 128-byte inodes and 2038 limit.
  - First `e2fsck -D` run: inode 13 refcount repaired from `1 -> 5`, exits with status `1` (modified FS).
  - Second `e2fsck -D` run after mass link creation: inode 13 refcount repaired from `5 -> 46504`, exits with status `1`.
  - Final block usage rises from `766` to `16390`, consistent with many added directory entries.
- **Integration role**: Canonical oracle compared via `cmp`; any drift fails test.
- **Risks**:
  - Brittle against version/output wording changes (`mke2fs` warnings, formatting, progress text).
  - Exact numeric expectations depend on directory layout math and fsck behavior.

### FILE: `sources/base-system/e2fsprogs/tests/f_large_dir_csum/is_slow_test`
- **Purpose**: Empty file; no executable content.
- **Integration role**: Likely a harness marker by file presence (not content) to classify this case as slow.
- **Risks**: If harness marker semantics change, this file may stop having effect; nothing self-documenting inside.

### FILE: `sources/base-system/e2fsprogs/tests/f_large_dir_csum/name`
- **Purpose**: Human-readable test description: “optimize 3 level htree directories with metadata checksums”.
- **Integration role**: Label/metadata used by test runner output.
- **Risk**: Minimal; descriptive string only.

### FILE: `sources/base-system/e2fsprogs/tests/f_large_dir_csum/script`
- **Purpose**: Constructs and validates a stress case for large indexed directories (`htree`) with `metadata_csum`, then checks `e2fsck -D` optimization/repair behavior.
- **Important symbols/config**:
  - Geometry constants: `BLOCKSZ=1024`, `NAMELEN=255`, `INODESZ=128`, checksum/tail sizes.
  - Derived sizing:
    - `DIRENT_PER_LEAF=((1024-12)/(255+8))=3`
    - `INDEX_L1=((1024-32-8)/8)=123`
    - `INDEX_L2=((1024-8-8)/8)=126`
    - `DIRBLK=3 + 123*126 = 15501`
    - `ENTRIES=15501*3 = 46503`
    - `FSIZE=DIRBLK*2 = 31002` (matches expected mkfs block count).
  - FS features: `extents,64bit,large_dir,uninit_bg,metadata_csum`.
- **Execution flow**:
  1. `mke2fs` creates image.
  2. `debugfs` seeds `/foo` with enough links to trigger indexed-dir behavior.
  3. First `e2fsck -yfD` run.
  4. `debugfs` adds links up to `ENTRIES` (progress log every 5000 entries if elapsed >10s).
  5. Second `e2fsck -yfD`, normalize output with `filter.sed`, compare to `expect`.
- **Dependencies**:
  - Tools/vars: `$MKE2FS`, `$DEBUGFS`, `../e2fsck/e2fsck`, `sed`, `cmp`, `diff`, and harness vars (`$test_name`, `$test_dir`, `$cmd_dir`, `$TMPFILE`).
- **Integration role**: Regression guard for large-dir checksum + directory optimization correctness across repeated fsck passes.
- **Risks**:
  - High runtime due tens of thousands of `debugfs ln` operations.
  - Sensitive to tool output changes and filesystem algorithmic changes.
  - Uses deprecated 128-byte inode size; warning text may vary by version.

