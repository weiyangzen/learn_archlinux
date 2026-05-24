# Research: sources/base-system/e2fsprogs/tests/f_create_symlinks/expect

Source group: `group-001643-f4304986bcc2`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/base-system/e2fsprogs/tests/f_create_symlinks/expect`
**Purpose**
- Golden output for a regression test that exercises symlink creation across storage modes in an ext filesystem with `inline_data` and `extents` enabled.

**Important symbols/configuration captured**
- Filesystem setup: `mke2fs -b 1024 -g 256 -O inline_data,extents -I 256 ... 1024`.
- Symlink target lengths tested: `30, 60, 70, 500, 1023, 1024, 1500`.
- Observed behavior:
- `30`: fast symlink (`Blockcount: 0`, no extents).
- `60`, `70`: symlink inode has flag `0x10000000` and `system.data` xattr (inline-data path), still `Blockcount: 0`.
- `500`, `1023`: regular data-block backed symlink with extents flag `0x80000`, `Blockcount: 2`.
- `1024`, `1500`: creation fails with `Invalid argument ... ext2fs_symlink`, and later `stat` reports not found.
- Pre/post `fsck` both end with `Exit status is 0`.

**Dependencies**
- Output format from `mke2fs`, `fsck`, and `debugfs` (including exact wording/field order after filtering).

**Integration role**
- Serves as exact comparator baseline for `script`; validates storage-mode transitions and max accepted symlink target length under this test geometry.

**Risks**
- Highly brittle to tool output wording/format changes.
- Boundary assumptions (accept up to `1023`, reject `1024+`) are test-critical; any library behavior change will break expected output.

**Study notes**
- This fixture implicitly documents threshold behavior and inode flag/xattr patterns for symlink storage mode selection.

---

### `sources/base-system/e2fsprogs/tests/f_create_symlinks/name`
**Purpose**
- Human-readable test label: “create fast, inlinedata, and regular symlinks”.

**Integration role**
- Consumed by test harness for reporting (`$test_description`).

**Risks**
- None functionally; only affects readability of test output.

**Study notes**
- The name correctly matches the three observed storage classes in `expect`.

---

### `sources/base-system/e2fsprogs/tests/f_create_symlinks/script`
**Purpose**
- Executes the symlink-mode regression test, captures normalized output, and diffs against `expect`.

**Important symbols/configuration**
- Gate: skips when `debugfs` is unavailable (`$DEBUGFS_EXE` check).
- Filesystem/check settings:
- `FSCK_OPT=-yf`
- `mke2fs` with `-O inline_data,extents -I 256`, 1KiB block size/group 256.
- Test lengths: loop over `30 60 70 500 1023 1024 1500`.
- Data generation: Perl one-liner `print 'x' x $i`.
- Normalization: `sed -f $cmd_dir/filter.sed`; strips times via `grep -v "time: "`.

**Dependencies**
- External tools: `dd`, `gunzip`, `perl`, `sed`, `grep`, `cmp`, `diff`, plus e2fsprogs binaries (`mke2fs`, `fsck`, `debugfs`).
- Harness-provided vars: `$MKE2FS`, `$FSCK`, `$DEBUGFS`, `$TMPFILE`, `$cmd_dir`, `$test_name`, `$test_description`, `$DIFF_OPTS`.

**Integration role**
- Acts as the runnable test driver in the e2fsprogs test framework: creates image, performs ops, validates via `cmp`, and emits `.ok` or `.failed` artifacts.

**Risks**
- `expect.gz` path likely has a variable bug: writes gunzip output to `$EXP1` while comparator uses `$EXP` (`$test_name.tmp`).
- Output redirection inconsistency: `mke2fs` output appends to `$OUT` while most generated lines go to `$OUT.new`; this split can complicate determinism/debugging.
- Reliance on exact CLI output remains fragile across tool/version changes.

**Study notes**
- Good boundary-focused test design: verifies both success and failure paths and re-runs `fsck` after mutations to catch metadata corruption.

