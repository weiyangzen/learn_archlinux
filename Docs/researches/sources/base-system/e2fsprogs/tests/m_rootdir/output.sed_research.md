# Research: sources/base-system/e2fsprogs/tests/m_rootdir/output.sed

Source group: `group-001893-bfb832e53328`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE: `sources/base-system/e2fsprogs/tests/m_rootdir/expect`

**Purpose**
- Golden expected log for the `m_rootdir` test after output normalization.
- Captures filesystem metadata (`dumpe2fs`), selected inode stats (`debugfs stat`), extent maps (`debugfs ex`), and `fsck` pass summary.

**Important symbols/configuration**
- Ext4 feature set shown explicitly: `metadata_csum`, `64bit`, journaling, extents, etc.
- Uses placeholders (`Inode: III`, `AAA-BBB`, `AAA`, `X`, `Y`) indicating dynamic values were scrubbed by `sed`.
- Includes edge-case file sizes:
  - `0` (`emptyfile`)
  - `32768` (`bigfile`)
  - `1073741825` for sparse/large files.

**Dependencies**
- Depends on stable formatting of `dumpe2fs`, `debugfs`, and `fsck` output after filters.
- Coupled to `output.sed` and shared `filter.sed` normalization behavior.

**Integration role**
- Final oracle used by `cmp` in the test script to decide pass/fail.
- Verifies `mke2fs -d <dir>` rootdir population preserves intended file/dir layout and extents.

**Risks**
- Fragile to upstream output format drift (tool wording/spacing changes).
- Feature/output differences across e2fsprogs versions can cause false negatives.
- Implicitly tests `/fifo` via `debugfs: stat /fifo` line presence, but without explicit success fields.

**Study notes**
- Compare against raw output plus sed filters to understand what variability is intentionally ignored.
- Extent sections are key for sparse-file correctness validation.

---

### FILE: `sources/base-system/e2fsprogs/tests/m_rootdir/output.sed`

**Purpose**
- Normalizes non-deterministic or environment-specific log fields so comparisons are stable.

**Important symbols/configuration**
- Regex 1 maps one `debugfs ex` line shape to:
  - `X <lvl/entries> <logical/physical> <range> AAA-BBB <length>`
- Regex 2 maps another extent line shape to:
  - `Y ... AAA <length>`
- Additional sanitizers:
  - Drop mode tail: `s/Mode:.*$//`
  - Strip user info while keeping `Size:`
  - Replace numeric inode IDs with `Inode: III`

**Dependencies**
- Requires `sed` with POSIX character classes and backreferences.
- Assumes exact enough formatting from `debugfs` output for regex capture groups.

**Integration role**
- Applied after shared `filter.sed` in script pipeline before `cmp`.
- Core reproducibility mechanism for cross-run/cross-host test determinism.

**Risks**
- Regexes are format-sensitive; minor column/order changes can bypass normalization.
- Over-normalization can mask real regressions if meaningful fields are scrubbed.
- No explicit guard for unmatched lines; silent drift may only appear as large diff noise.

**Study notes**
- Keep this file in sync with any `debugfs ex` output format updates.
- When test diffs spike, inspect whether failure is semantic or normalization mismatch first.

---

### FILE: `sources/base-system/e2fsprogs/tests/m_rootdir/script`

**Purpose**
- End-to-end test driver: builds a directory tree, creates ext4 image via `mke2fs -d`, inspects image, normalizes logs, compares with expected output.

**Important symbols/configuration**
- Test gate: skips if `debugfs` executable is unavailable.
- Builds fixtures under `MKFS_DIR`:
  - empty file, fixed-size file, sparse file with far seeks, large zero file + hardlink, symlink, dirs, nested file.
- Filesystem creation:
  - `-T ext4 -O metadata_csum,64bit -E lazy_itable_init=1 -b 1024 -d $MKFS_DIR ... 16384`
- Inspection flow:
  - `dumpe2fs`
  - `debugfs stat` subset (`egrep "(stat|Size:|Type:)"`)
  - `debugfs ex` extents
  - `fsck -f -n`
- Normalization:
  - `sed -f $cmd_dir/filter.sed -f $test_dir/output.sed -e "s;$TMPFILE;test.img;"`

**Dependencies**
- External tools/vars: `mke2fs`, `dumpe2fs`, `debugfs`, `fsck`, `sed`, `dd`, `tr`, `egrep`, and harness vars (`$TMPFILE`, `$test_name`, `$test_dir`, etc.).
- Relies on shell behavior and filesystem semantics (sparse file creation via `dd seek`).

**Integration role**
- One regression test in e2fsprogs test suite validating rootdir-to-image population and metadata/extents consistency.
- Produces `.ok` or `.failed` artifact for harness consumption.

**Risks**
- Version/locale/output-format sensitivity despite normalization.
- Sparse/large file behavior may vary on unusual platforms/filesystems.
- Uses `/dev/zero`, `dd`, and large logical seeks; may expose platform-specific tool quirks.
- `stat /fifo` is requested though no FIFO is created; behavior depends on expected missing-entry output pattern.

**Study notes**
- Good reference for how e2fsprogs tests build deterministic image-content assertions.
- If extending coverage, add fixture creation + matching `expect` updates together with sed normalization review.

