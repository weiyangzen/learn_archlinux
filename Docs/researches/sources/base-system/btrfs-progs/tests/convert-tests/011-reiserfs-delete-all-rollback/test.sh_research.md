# Research: sources/base-system/btrfs-progs/tests/convert-tests/011-reiserfs-delete-all-rollback/test.sh

## Purpose
This test validates `btrfs-convert` behavior for a ReiserFS source filesystem when user data is deleted after conversion and then rollback is performed. It ensures rollback still restores the original ReiserFS image and data integrity even after aggressive post-conversion file removal.

## Important Symbols And Config
- `source "$TEST_TOP/common"` and `source "$TEST_TOP/common.convert"`: imports shared test harness helpers.
- `check_kernel_support_reiserfs`: skips test when kernel lacks ReiserFS support.
- `check_prereq btrfs-convert`, `check_global_prereq mkreiserfs`: prerequisite binaries.
- `setup_root_helper`, `prepare_test_dev`: test device and privilege setup.
- `do_test(features, msg, nodesize, mkreiserfs args...)`: main scenario wrapper.
- `convert_test_*` helpers used:
  - `convert_test_preamble`, `convert_test_prep_fs`, `convert_test_do_convert`, `convert_test_post_rollback`.
  - checksum helpers: `convert_test_gen_checksums`, `convert_test_post_check_checksums`.
- Deletion step:
  - `find "$TEST_MNT" ... -path '*reiserfs_saved' -prune -o -exec rm -vrf "{}" \;`
  - Explicitly preserves `reiserfs_saved` directory required for rollback.
- Loop coverage:
  - Features: `''` and `'block-group-tree'`.
  - Nodesize args to converter: `4096`, `16384`, `65536` with `mkreiserfs -b 4096` input FS creation.

## Dependencies
- Runtime tools: `btrfs-convert`, `mkreiserfs`, `find`, `rm`, mount/umount tooling.
- Test harness variables/functions from `common` and `common.convert`.
- Root/sudo helper integration through `$SUDO_HELPER` and `run_check*` wrappers.
- Kernel support for ReiserFS mount/rollback verification path.

## Integration Role
- Located in `convert-tests` suite; acts as a regression guard for rollback robustness after destructive post-conversion operations.
- Exercises both default and `block-group-tree` conversion feature sets, increasing coverage for modern Btrfs metadata layout choices.
- Uses checksum snapshots before conversion and verifies after conversion and after two rollback remount cycles, catching persistence or remount-time corruption regressions.

## Risks
- `find ... -exec rm -vrf` is intentionally destructive; incorrect prune logic could remove rollback metadata and invalidate test intent.
- Behavior depends on kernel ReiserFS support; environments without it will skip, reducing effective CI coverage.
- Nodesize variations may expose environment-specific mount limitations, potentially causing flaky outcomes across kernels/configs.
- Test assumes helper wrappers correctly mount the intended test devices; misconfiguration could produce false positives/negatives.

## Study Notes
- Core assertion is not just successful rollback once, but data integrity across repeated ReiserFS remount after rollback.
- The preserved `reiserfs_saved` directory is central: conversion rollback relies on this image; deletion pattern is crafted to stress everything else.
- `convert_can_mount` early return means some feature combinations may only test conversion execution path if mount is unsupported.
