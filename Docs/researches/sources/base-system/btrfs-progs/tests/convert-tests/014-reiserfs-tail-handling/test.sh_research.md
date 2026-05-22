# Research: `sources/base-system/btrfs-progs/tests/convert-tests/014-reiserfs-tail-handling/test.sh`

## Purpose
This test validates `btrfs-convert` behavior when converting ReiserFS files that exercise combinations of:
- sparse holes,
- aligned data blocks (4 KiB indirect-block-backed data), and
- ReiserFS tails (small end-of-file data packed differently in ReiserFS).

It is specifically checking data integrity after conversion, not only structural FS validity.

## Important Symbols and Configuration
- `source "$TEST_TOP/common"` and `source "$TEST_TOP/common.convert"`: pulls in shared test harness helpers.
- `check_kernel_support_reiserfs`: skips test if kernel lacks ReiserFS support.
- Prereq gates:
  - `check_prereq btrfs-convert`
  - `check_global_prereq md5sum`
  - `check_global_prereq mkreiserfs`
- Environment prep:
  - `setup_root_helper`
  - `prepare_test_dev`
- Input fixtures:
  - `input`: 8192 bytes of `a`
  - `input2`: 8192 bytes of `b`
- FS creation config:
  - `default_mkfs="mkreiserfs -b 4096"` (forces 4 KiB block size)
  - `convert_test_preamble '' 'tail conversion test' 16k "$default_mkfs"`
  - `convert_test_prep_fs reiserfs $default_mkfs`
- Test files created under `$TEST_MNT`:
  - `hole`
  - `1k`
  - `4k`
  - `5k`
  - `hole-1k`
  - `4k-hole`
  - `4k-hole-1k`
- Integrity mechanism:
  - pre-conversion associative array `declare -A SUMS`
  - per-file `md5sum` snapshot before conversion
  - recompute and exact compare after conversion/mount.

## Dependencies
- Runtime tools: `btrfs-convert`, `md5sum`, `mkreiserfs`, `dd`, `truncate`.
- Kernel capability: ReiserFS support must be enabled.
- Test framework functions from shared scripts (`common`, `common.convert`), including `run_check`, mount/umount wrappers, and conversion flow helpers.
- Elevated privileges via `$SUDO_HELPER` for filesystem writes/mount operations.

## Integration Role
This script is part of `btrfs-progs` convert-tests and serves as a regression guard for edge-case data-layout conversion from ReiserFS to Btrfs. It complements generic convert checks by asserting payload equality across files representing different extent/tail/hole layouts, helping catch silent data corruption that metadata-only checks could miss.

## Risks and Weak Points
- Hash choice: uses `md5sum` (adequate for accidental corruption detection, not collision-resistant in adversarial scenarios).
- Filename coupling: `SUMS` keys include full mount-path names; test assumes same path namespace after remount.
- Coverage scope: fixed file patterns and sizes; does not explore randomized or large-scale tail/extent combinations.
- Environment sensitivity: depends on deprecated/optional ReiserFS kernel support; often skipped in modern kernels.

## Study Notes
- The script intentionally separates tail data (`input2`) from main block data (`input`) to localize failures in conversion handling.
- It creates both sparse extension patterns (`truncate` then writes with `seek`) and contiguous block data to exercise mixed extent states.
- Comment in header clarifies why this test compares content hashes in addition to relying on filesystem check tooling.
