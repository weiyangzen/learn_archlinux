# Research: sources/base-system/e2fsprogs/tests/m_rootgnutar/mkgnutar.pl

Source group: `group-001895-d7ceaa9931b9`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/base-system/e2fsprogs/tests/m_rootgnutar/expect`
- **Purpose:** Golden output fixture for the `m_rootgnutar` test; validates deterministic behavior of ext4 image creation from tar input and round-trip checks.
- **Important symbols/config:** Contains normalized `dumpe2fs`, `debugfs stat`, `debugfs ex`, file listing, and `fsck` pass output; placeholders like `Inode: III` and extent address masks (`AAA-BBB`) indicate post-processing by `output.sed`.
- **Dependencies:** Depends on stable formatting from `mke2fs`, `dumpe2fs`, `debugfs`, `fsck`, plus filtering rules from `filter.sed` and `output.sed`.
- **Integration role:** Final comparator target (`cmp -s "$OUT" "$EXP"`). Any behavior drift in tar import, inode/block allocation reporting, or debug output formatting causes failure.
- **Risks:** Fragile against upstream output format changes (tool version differences), filesystem feature defaults, and locale/whitespace variation.
- **Study notes:** Confirms duplicate-vs-unique tar archives converge to identical filesystem state and identical normalized observable metadata.

## `sources/base-system/e2fsprogs/tests/m_rootgnutar/mkgnutar.pl`
- **Purpose:** Perl fallback tar writer used when GNU tar is unavailable; builds ustar-like archives for test reproducibility.
- **Important symbols/config:** Options `--directory`, `--mtime`, `--nopadding`, `--no-recursion`, `--verbose`; `recurse_dir` for deterministic entry collection; manual header `pack(...)`; checksum insertion at bytes 148–154; optional end-of-archive + record padding.
- **Dependencies:** Perl core (`Getopt::Long`, `Fcntl`), POSIX file metadata (`lstat`, `readlink`), environment identity (`LOGNAME`/`USER`).
- **Integration role:** Produces both duplicate-entry and unique-entry tarballs in the test script, enabling parity with GNU tar flow.
- **Risks:** Limited type support (regular/dir/symlink only), simplistic ownership handling (`$<`, `$(`), and potential incompatibility with strict GNU tar edge semantics.
- **Study notes:** Critical for portability of the test suite on systems lacking GNU tar while keeping deterministic mtimes and entry ordering.

## `sources/base-system/e2fsprogs/tests/m_rootgnutar/output.sed`
- **Purpose:** Normalization filter that removes nondeterministic values from test output before comparison.
- **Important symbols/config:** Two regex rewrites for extent maps (`X`/`Y` forms), scrubbing `Mode:` and user fields, inode-number canonicalization to `III`.
- **Dependencies:** Assumes specific `debugfs ex` and `stat` output shapes; runs after base filter (`$cmd_dir/filter.sed`) in the script pipeline.
- **Integration role:** Stabilizes golden-output comparisons across runs/environments by masking volatile inode/block/user data.
- **Risks:** Regex brittleness if upstream output format changes; may under-mask new volatile fields or over-mask meaningful regressions.
- **Study notes:** Encodes which output variance is considered acceptable noise versus semantic failure.

## `sources/base-system/e2fsprogs/tests/m_rootgnutar/script`
- **Purpose:** End-to-end regression test: build tar inputs (unique and duplicate entries), create ext4 images via `mke2fs -d`, inspect/round-trip, and assert deterministic equivalence.
- **Important symbols/config:** `use_mkgnutar` fallback switch; prerequisites (`debugfs`, `HAVE_ARCHIVE_H`); archive paths (`MKFS_TAR`, `MKFS_DIR`); fixed fs params (`ext4`, `metadata_csum,64bit`, block size 1024, `lazy_itable_init=1`); two debugfs command files (`cmd1`, `cmd2`); final compare to `expect`.
- **Dependencies:** `mke2fs`, `dumpe2fs`, `debugfs`, `fsck`, `cmp`, `sed`, `dd`, `truncate`, GNU tar or `mkgnutar.pl`, plus local filter scripts.
- **Integration role:** Verifies tar-to-ext4 import semantics, especially duplicate file handling (unlink/overwrite path), directory duplicate safety, and tar→ext4→tar round-trip identity against unique canonical tar.
- **Risks:** External-tool/version sensitivity, shell command portability (`type ztar` check looks unusual), dependence on exact filtered output, and cleanup/order assumptions in temporary paths.
- **Study notes:** Core invariant is that `dupl` and `uniq` tarballs yield identical normalized logs and identical reconstructed tar matching `MKFS_TAR.uniq`.

