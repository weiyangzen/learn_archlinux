# Research: sources/base-system/e2fsprogs/tests/m_hugefile/script

Source group: `group-001874-4dec48c5766c`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE: `sources/base-system/e2fsprogs/tests/m_hugefile/expect`

**Purpose**
- Golden output for the `m_hugefile` test case.
- Verifies that creating a `hugefile` filesystem, running fsck, and inspecting extents all complete with expected high-level results.

**Important symbols / output anchors**
- `mke2fs -F -T hugefile test.img 4T`
- Fsck pass sequence (`Pass 1` … `Pass 5`) and `Exit status is 0`
- File/block usage summary: `13/1048576 files`, `1073709417/1073741824 blocks`
- Extent summary tail:
  - `Last logical block: 1073610751`
  - `Last physical block: 1073741823`

**Dependencies**
- Depends on deterministic-ish formatting after filtering (`filter.sed` in script).
- Coupled to behavior/output of `mke2fs`, `e2fsck`, and `debugfs`.

**Integration role**
- Final comparator target (`cmp`) for the test harness output log.
- Encodes expected successful behavior for huge-file allocation layout and integrity checks.

**Risks**
- Fragile against benign output changes (tool wording, spacing, progress display, counts with version changes).
- Large numeric expectations may drift if allocation policy changes.

**Study notes**
- The mismatch between last logical and physical blocks implies physical padding/alignment effects for hugefile placement, not full logical coverage to end-of-device.

---

### FILE: `sources/base-system/e2fsprogs/tests/m_hugefile/name`

**Purpose**
- Human-readable test description: `create a hugefile fs with a single huge file`.

**Important symbols / configuration**
- Single-line descriptor consumed by the test framework (`$test_description` usage inferred from script output).

**Dependencies**
- Test harness conventions for loading `name` metadata.

**Integration role**
- Improves reporting clarity in pass/fail lines.

**Risks**
- Minimal; only reporting quality impact if stale/inaccurate.

**Study notes**
- Confirms intent: one huge file, not multi-file distribution behavior.

---

### FILE: `sources/base-system/e2fsprogs/tests/m_hugefile/script`

**Purpose**
- End-to-end functional test script for ext4 hugefile profile creation and extent continuity validation.

**Important symbols / configuration**
- Harness vars: `FSCK_OPT=-fn`, `OUT`, `EXP`, `CONF`.
- OS skip gate: skips `Darwin`, `GNU`, `FreeBSD` (comment says would create ~44GB fs there).
- Dynamic `mke2fs` profile via `MKE2FS_CONFIG=$CONF`:
  - Features: `extent, huge_file, flex_bg, uninit_bg, dir_nlink, extra_isize, ^resize_inode, sparse_super2`
  - Hugefile controls: `make_hugefiles=1`, `hugefiles_dir=/store`, `hugefiles_name=big-data`, `num_hugefiles=1`, `hugefiles_align=256M`, `zero_hugefiles=false`
  - Layout knobs: `packed_meta_blocks=1`, `num_backup_sb=0`, `inode_ratio=4194304`, `flex_bg_size=262144`
- Core actions:
  - Create filesystem: `$MKE2FS -F -T hugefile $TMPFILE 4T`
  - Check filesystem: `$FSCK -fn -N test_filesys $TMPFILE`
  - Inspect extents: `$DEBUGFS -R "extents /store/big-data" $TMPFILE`
- AWK validation logic:
  - Parses leaf extents only (`level == total_levels`)
  - Checks logical/physical extent length consistency
  - Checks logical continuity; warns on physical discontinuity (except first extent)
  - Emits last logical/physical block values
- Normalization + verification:
  - `sed -f $cmd_dir/filter.sed`
  - `cmp -s $OUT $EXP`, emit `.ok` or `.failed` diff artifact.

**Dependencies**
- External tools: `uname`, `mke2fs`, `e2fsck/fsck`, `debugfs`, `tr`, `awk`, `sed`, `cmp`, `diff`.
- Relies on harness-provided env vars (`$MKE2FS`, `$FSCK`, `$DEBUGFS`, `$TMPFILE`, `$test_name`, `$test_dir`, `$cmd_dir`, etc.).

**Integration role**
- Regression test guarding hugefile profile behavior and extent mapping assumptions.
- Bridges config-generation, FS creation, integrity check, and structural extent verification.

**Risks**
- Parser fragility: `tr`/`awk` assumes stable `debugfs extents` column layout.
- Environment sensitivity: OS-specific skip logic and huge sparse image behavior can vary by platform/kernel/filesystem backend.
- Exact expected numerics may drift across e2fsprogs versions or allocator policy updates.

**Study notes**
- `-N test_filesys` on fsck is likely harness-specific naming/label behavior; verify in parent framework when tracing failures.
- Physical continuity warnings are informational in output stream; test pass/fail is still determined by final log comparison to expected file.

