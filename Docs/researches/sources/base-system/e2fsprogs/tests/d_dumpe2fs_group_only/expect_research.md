# Research: sources/base-system/e2fsprogs/tests/d_dumpe2fs_group_only/expect

Source group: `group-001582-99cb9c6cd287`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/base-system/e2fsprogs/tests/d_dumpe2fs_group_only/expect`

**Purpose**
- Golden output for the `dumpe2fs -g` “group-only” test case after creating and checking a large ext4 filesystem.

**Important symbols / configuration captured**
- Filesystem geometry: `1048576` blocks, `4096` block size, `262144` inodes.
- Sparse-super backup locations listed (e.g., `32768`, `98304`, …, `884736`).
- `e2fsck` pass sequence and expected clean exit: `Exit status is 0`.
- Core verification target: the `group:block:super:gdt:bbitmap:ibitmap:itable` table from `dumpe2fs -g`.
- Table shows:
  - Which groups contain superblock/GDT copies (`super`/`gdt` set vs `-1`).
  - Metadata placement shifts in later groups (notably around group `16+` with high block numbers).

**Dependencies**
- Depends on deterministic enough output after filtering (script applies `filter.sed`).
- Coupled to tool behavior from `mke2fs`, `fsck`, and `dumpe2fs`.

**Integration role**
- Acts as expected baseline for `cmp`/`diff` in the test harness.
- Detects regressions in group metadata reporting format/content for `dumpe2fs -g`.

**Risks**
- Sensitive to format or allocator/layout changes across e2fsprogs versions/platforms.
- Large static fixture can become stale if ext4 placement policies evolve.

**Study notes**
- Read this as an assertion of *layout semantics*, not just command success.
- The `-1` markers are meaningful: absence of backup super/GDT in most groups.

---

### `sources/base-system/e2fsprogs/tests/d_dumpe2fs_group_only/name`

**Purpose**
- Human-readable test title: `dumpe2fs group only mode`.

**Important symbols / configuration**
- Single-line descriptor used by test infrastructure for reporting.

**Dependencies**
- Consumed by the surrounding test runner naming conventions.

**Integration role**
- Improves log readability and failure triage.

**Risks**
- Minimal; only risk is mismatch with script behavior if renamed ambiguously.

**Study notes**
- Keep aligned with script intent (`dumpe2fs -g` coverage).

---

### `sources/base-system/e2fsprogs/tests/d_dumpe2fs_group_only/script`

**Purpose**
- End-to-end test driver that builds an ext4 image, runs fsck, dumps group-only metadata, filters output, and compares to expected fixture.

**Important symbols / configuration**
- Platform guard: skips on Darwin (`HFS+` sparse-file limitation note).
- Binary guard: skips if `debugfs` executable missing (`$DEBUGFS_EXE` check).
- Image creation:
  - `$MKE2FS -F -o Linux -b 4096 -O has_journal -T ext4 $TMPFILE 1048576`
- Check phase:
  - `$FSCK -fy -N test_filesys $TMPFILE`
  - Captures and appends `Exit status is $status`.
- Dump phase:
  - `$DUMPE2FS -g $TMPFILE`
- Normalization:
  - `sed -f $cmd_dir/filter.sed $OUT.new > $OUT`
- Assertion:
  - `cmp -s $OUT $EXP`; on fail writes diff to `$test_name.failed`.

**Dependencies**
- External tools/env vars: `uname`, `gunzip`, `sed`, `cmp`, `diff`, plus `$MKE2FS`, `$FSCK`, `$DUMPE2FS`, `$DEBUGFS_EXE`.
- Test harness variables: `$test_name`, `$test_description`, `$test_dir`, `$cmd_dir`, `$TMPFILE`, `$DIFF_OPTS`.
- Optional compressed expectation path (`expect.gz`).

**Integration role**
- Canonical regression test for `dumpe2fs -g` output stability in e2fsprogs test suite.
- Produces `.ok`/`.failed` artifacts for harness-level pass/fail accounting.

**Risks**
- Possible script bug in decompression branch: `EXP=$test_name.tmp` but output redirected to `$EXP1` (variable mismatch likely unintended).
- `FSCK_OPT=-fy` is set but not used (potential dead config).
- Strict byte-compare may fail on benign output drift if filtering is incomplete.

**Study notes**
- The value of this test is high signal on metadata-layout reporting changes.
- Investigate the `$EXP1` vs `$EXP` inconsistency before relying on `expect.gz` path.

