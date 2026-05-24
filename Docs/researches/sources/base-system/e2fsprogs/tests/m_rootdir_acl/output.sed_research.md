# Research: sources/base-system/e2fsprogs/tests/m_rootdir_acl/output.sed

Source group: `group-001894-75f5c546c7b8`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/base-system/e2fsprogs/tests/m_rootdir_acl/expect`

- **Purpose:** Golden expected output for the `m_rootdir_acl` test after filtering. Validates ext4 image creation from a populated directory tree with inline data + POSIX ACL xattrs.
- **Important symbols/configuration captured:**
  - Filesystem feature set includes `ext_attr`, `inline_data`, `64bit`, `metadata_csum`.
  - Inode size fixed at `512` and block size `1024`.
  - Debugfs `stat` checks for representative file types/sizes: empty file, normal file, sparse file, huge zero file, dirs.
  - ACL validation via `ea_list`: `system.posix_acl_access` and `system.posix_acl_default` payloads on `acl_dir`; access ACL on `acl_dir/file`.
  - Final `fsck -n` pass summary and object/block counts.
- **Dependencies implied:** output of `mke2fs`, `dumpe2fs`, `debugfs`, `e2fsck`, plus sed normalization pipeline.
- **Integration role:** Primary comparator target for `cmp -s $OUT $EXP`.
- **Risks/fragility:** Byte-level ACL blob expectations and exact output ordering can vary by platform/fs behavior, motivating alternate baseline (`expect2`).
- **Study notes:** `Inode: III` placeholders indicate inode numbers are intentionally normalized by `output.sed`.

## `sources/base-system/e2fsprogs/tests/m_rootdir_acl/expect2`

- **Purpose:** Alternate golden output for the same test, accepted to handle nondeterministic attribute ordering.
- **Important delta vs `expect`:**
  - In `ea_list acl_dir`, order of `system.posix_acl_default` and `system.posix_acl_access` is swapped.
  - Everything else is effectively the same baseline.
- **Dependencies implied:** Same toolchain and filter assumptions as `expect`.
- **Integration role:** Fallback comparator (`cmp -s $OUT $EXP2`) for environments (noted in script: btrfs ordering issue).
- **Risks/fragility:** Only covers one known ordering variant; further nondeterminism could still fail test.
- **Study notes:** This file documents known real-world instability without weakening semantic ACL checks.

## `sources/base-system/e2fsprogs/tests/m_rootdir_acl/output.sed`

- **Purpose:** Normalization filter to scrub unstable fields from raw test output so golden files remain stable.
- **Important rules/symbols:**
  - Two large regex substitutions rewrite variable allocation-map style numeric lines into canonical `X ... AAA-BBB` / `Y ... AAA ...` forms.
  - `s/Mode:.*$//g` removes mode details.
  - `s/User:.*Size:/Size:/g` strips user/group identity noise between `User:` and `Size:`.
  - `s/^Inode: [0-9]*/Inode: III/g` masks inode numbers.
- **Dependencies implied:** POSIX `sed` regex behavior; designed to run after repo-wide `filter.sed`.
- **Integration role:** Applied in verification pipeline before `cmp`, reducing false negatives from environment-specific metadata.
- **Risks/fragility:** Regexes are tightly format-coupled; upstream output format changes can silently break normalization or over-match.
- **Study notes:** The test relies on deterministic textual normalization rather than structured parsing.

## `sources/base-system/e2fsprogs/tests/m_rootdir_acl/script`

- **Purpose:** End-to-end test driver that builds a source directory with varied files + ACLs, creates ext4 image with inline data, inspects it, and compares normalized output to goldens.
- **Important symbols/configuration:**
  - Early skips for missing `debugfs`, missing `setfacl`, GNU/Hurd (`uname -s == GNU`), or missing `posix_acl` xattr support.
  - Test data setup includes sparse files up to `1073741824` offset, hardlink, symlink, directories, and ACL-protected paths.
  - ACLs are injected via `setfacl --restore` heredocs for `acl_dir` and `acl_dir/file`.
  - `mke2fs` options: `-I 512`, `-O metadata_csum,inline_data,64bit`, `-E lazy_itable_init=1`, `-b 1024`, `-d $MKFS_DIR`.
  - Validation stages: `dumpe2fs`, `debugfs stat`, `debugfs ea_list`, `fsck -f -n`.
  - Output normalization: `$cmd_dir/filter.sed` + test-local `output.sed`, plus path rewrite to `test.img`.
  - Verification logic accepts either `expect` or `expect2`.
- **Dependencies:** `mktemp`, `dd`, `tr`, `setfacl`, `getfattr`, `grep`, `mke2fs`, `dumpe2fs`, `debugfs`, `e2fsck/fsck`, `sed`, `cmp`, `diff`.
- **Integration role:** Canonical regression test for directory-imported ext4 images preserving ACL xattrs under inline-data-enabled filesystem creation.
- **Risks/fragility:**
  - Platform capability dependence (ACL/xattr toolchain and filesystem behavior).
  - Text-format coupling to e2fsprogs tool output and sed filters.
  - Known ordering nondeterminism already patched by dual expected files.
- **Study notes:** The test intentionally uses large/sparse edge cases and 512-byte inodes to avoid SELinux xattr-induced variability.

