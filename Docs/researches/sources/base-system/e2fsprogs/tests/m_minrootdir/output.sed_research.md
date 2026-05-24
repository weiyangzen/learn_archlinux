# Research: sources/base-system/e2fsprogs/tests/m_minrootdir/output.sed

Source group: `group-001880-603b0e927865`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/base-system/e2fsprogs/tests/m_minrootdir/expect`

- **Purpose**: Golden output for the `m_minrootdir` regression test. It defines expected filesystem metadata/layout before and after two `resize2fs -M` minimization passes.
- **Important symbols/configuration**:
  - Initial FS: ext4, 1 KiB block size, 16384 blocks, 1024 inodes, selected features (`extent`, `64bit`, `metadata_csum`, etc.).
  - After first minify: 338 blocks, 512 inodes, 151 free blocks.
  - After second minify: 188 blocks, 1 free block.
  - Uses normalized placeholders (`III` for inode numbers, `AAA-BBB` for physical extents) to absorb non-deterministic values.
  - Verifies `debugfs stat`, `debugfs ex`, and `fsck` pass summaries.
- **Dependencies**: Output shape depends on `mke2fs`, `dumpe2fs`, `debugfs`, `tune2fs`, `resize2fs`, `e2fsck`, plus sed filters that normalize unstable fields.
- **Integration role**: Final oracle used by `cmp` in the test script; any behavioral change in min-size calculation, extent mapping, or metadata reporting will surface as diff.
- **Risks**:
  - Highly format-sensitive; upstream message wording/column changes can fail test despite functional correctness.
  - Kernel/userspace/version-dependent allocator differences could leak through if not fully normalized.
- **Study notes**:
  - Tracks idempotence trend of repeated `-M` (second shrink still reduces size).
  - Captures sparse/large-file edge behavior and near-full filesystem end-state (`187/188` blocks used).

---

## `sources/base-system/e2fsprogs/tests/m_minrootdir/output.sed`

- **Purpose**: Normalization filter turning variable numeric fields in `debugfs`/inode output into stable tokens so comparison against `expect` is reproducible.
- **Important symbols/configuration**:
  - First regex rewrites detailed extent lines to `X ... AAA-BBB ...`.
  - Second regex rewrites alternate extent/index format to `Y ... AAA ...`.
  - `s/Mode:.*$//g` and `s/User:.*Size:/Size:/g` remove volatile ownership/mode text.
  - `s/^Inode: [0-9]*/Inode: III/g` canonicalizes inode IDs.
- **Dependencies**: POSIX sed regex classes (`[[:space:]]`), and exact upstream output patterns from `debugfs stat/ex`.
- **Integration role**: Applied after generic `filter.sed` in script; directly determines whether benign runtime variance is ignored or causes spurious diffs.
- **Risks**:
  - Fragile to output grammar drift; regex misses/new formats can break determinism.
  - Over-normalization can hide meaningful regressions if too much signal is removed.
- **Study notes**:
  - Two extent regexes imply at least two line formats are expected from `debugfs ex` output.
  - This file is the key “stability shim” for cross-environment test portability.

---

## `sources/base-system/e2fsprogs/tests/m_minrootdir/script`

- **Purpose**: End-to-end test driver that builds a directory tree, creates an ext4 image from it, shrinks with `resize2fs -M` twice, then validates against expected output.
- **Important symbols/configuration**:
  - Gate: skips if `resize2fs` or `debugfs` executables missing.
  - Image creation: `mke2fs -T ext4 -b 1024 -d $MKFS_DIR ... 16384` with feature flags including `^has_journal`, `metadata_csum`, `64bit`, `^resize_inode`, `lazy_itable_init=1`.
  - Test data:
    - Sparse/huge files via `dd seek` (up to 1 GiB+ offsets).
    - `bigfile` fixed 32 KiB payload.
    - Directory, empty file, and content file.
  - Validation pipeline: `dumpe2fs`, `debugfs stat`, `debugfs ex`, `fsck -f -n`, then `tune2fs -m 0` + `resize2fs -M` twice.
  - Output post-processing: `filter.sed` + `output.sed`, temp-path replacement to `test.img`, then `cmp` with `expect`.
- **Dependencies**:
  - External tools/env vars: `dd`, `tr`, `mke2fs`, `dumpe2fs`, `debugfs`, `tune2fs`, `resize2fs`, `e2fsck`, `egrep`, `sed`, `cmp`, `diff`.
  - Harness variables: `$TMPFILE`, `$test_name`, `$test_dir`, `$cmd_dir`, `$DIFF_OPTS`.
- **Integration role**: Regression test in e2fsprogs test suite focused on minimum-rootdir sizing correctness and shrink safety across repeated minimization.
- **Risks**:
  - Very large seek offsets may behave differently on constrained/odd filesystems.
  - Reliance on exact CLI output formatting (mitigated but not eliminated by filters).
  - `metadata_csum`/`64bit` plus 1 KiB blocks create a specific layout profile; coverage may miss other feature combinations.
- **Study notes**:
  - Intentional two-pass shrink checks whether first `-M` leaves reclaimable slack.
  - Includes both sparse and non-sparse files to stress extent mapping and minimum-size estimator behavior.

