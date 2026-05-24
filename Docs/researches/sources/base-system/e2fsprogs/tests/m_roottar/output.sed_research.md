# Research: sources/base-system/e2fsprogs/tests/m_roottar/output.sed

Source group: `group-001897-b71765ea04f2`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/base-system/e2fsprogs/tests/m_roottar/expect`
- **Purpose:** Golden/reference output for the `m_roottar` test. It captures expected `dumpe2fs`, `debugfs stat`, and `fsck` results after building an ext4 image from a synthetic `/dev` tar stream.
- **Important symbols/config:**
  - Ext4 feature set expectation includes `metadata_csum`, `64bit`, journal, extents, etc.
  - Expected `/dev` inode types and device major/minor mappings (`console 05:01`, `null 01:03`, `tty 05:00`, etc.).
  - Uses normalized inode token `Inode: III` (not literal inode numbers), implying post-filter comparison.
- **Dependencies:** Produced by tools invoked in `script` (`mke2fs`, `dumpe2fs`, `debugfs`, `fsck`) after `sed` filtering.
- **Integration role:** Final oracle for `cmp` in test pass/fail decision.
- **Risks:**
  - Highly sensitive to output format drift across e2fsprogs versions.
  - Assumes stable filesystem layout/features for given mkfs options.
  - Device entry expectations can fail if tar-generation semantics change.
- **Study notes:** Read together with `output.sed` to understand which fields are intentionally stabilized vs expected exact.

### `sources/base-system/e2fsprogs/tests/m_roottar/mktar.pl`
- **Purpose:** Emits a tar archive on stdout containing predefined `./dev/*` entries (dirs, symlinks, character devices) for `mke2fs -d -` ingestion.
- **Important symbols/config:**
  - `@devfiles` table defines filename, mode, tar type (`0..5`), symlink target, device major/minor.
  - `SOURCE_DATE_EPOCH` support makes `mtime` reproducible.
  - Manual tar-header construction via `pack(...)` with `ustar` fields; checksum written to bytes 148..154.
- **Dependencies:** Perl runtime; consumed directly by `mke2fs` through pipe.
- **Integration role:** Deterministic fixture generator for device-node population test.
- **Risks:**
  - Handcrafted tar headers are brittle if format assumptions are wrong.
  - Only character devices are included; scope is narrow by design.
  - Type/mode mistakes would silently shift downstream expected inode metadata.
- **Study notes:** Good file for understanding minimal tar construction and deterministic test-fixture patterns.

### `sources/base-system/e2fsprogs/tests/m_roottar/output.sed`
- **Purpose:** Normalizes volatile output fields before comparing against `expect`.
- **Important symbols/config:**
  - Two large regex substitutions rewrite summary/stat lines to stable placeholders (`X ... AAA-BBB`, `Y ... AAA`).
  - Removes mode/user variability: `s/Mode:.*$//`, `s/User:.*Size:/Size:/`.
  - Replaces real inode numbers with `Inode: III`.
- **Dependencies:** Applied after common filter (`$cmd_dir/filter.sed`) in test script.
- **Integration role:** Makes cross-run/cross-environment diffs deterministic.
- **Risks:**
  - Over-broad regex can hide meaningful regressions.
  - Output grammar changes may bypass normalization and create false failures.
- **Study notes:** Central to test stability; any output-format update should review this first.

### `sources/base-system/e2fsprogs/tests/m_roottar/script`
- **Purpose:** End-to-end test driver: build filesystem image from tar stream, inspect it, fsck it, normalize logs, compare to expected output.
- **Important symbols/config:**
  - Preconditions: executable `debugfs`; `HAVE_ARCHIVE_H` in `../lib/config.h` (libarchive support).
  - Core mkfs command: `mke2fs -o Linux -T ext4 -O metadata_csum,64bit -E lazy_itable_init=1 -b 1024 -d - ... 16384`.
  - Debugfs command file enumerates `stat` checks for `/dev` entries.
  - Filters: `$cmd_dir/filter.sed`, then `output.sed`, then path rewrite to `test.img`.
  - Verification: `cmp -s` against `expect`; emits `.ok` or `.failed` diff artifact.
- **Dependencies:** `perl`, `mke2fs`, `dumpe2fs`, `debugfs`, `fsck`, `sed`, `grep`, `cmp`, `diff`; test harness env vars (`$TMPFILE`, `$test_name`, etc.).
- **Integration role:** Regression guard for tar-to-ext4 population of root-like device tree and metadata consistency.
- **Risks:**
  - Toolchain/version output changes can break golden comparisons.
  - Skips entirely when debugfs/libarchive missing, reducing coverage.
  - `lazy_itable_init=1` could increase sensitivity to expectations if inspection timing/output semantics change.
- **Study notes:** This is a canonical “golden output” integration test; failures should be triaged by separating real metadata regressions from formatting drift.

