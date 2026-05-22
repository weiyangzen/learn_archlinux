# Research: sources/base-system/btrfs-progs/tests/misc-tests/025-zstd-compression/test.sh

## Purpose
`test.sh` validates `btrfs-progs` support for zstd-compressed extents in a prebuilt image and ensures data restoration fidelity across zlib/lzo/zstd-compressed files.

## Important Symbols / Flow
- `source "$TEST_TOP/common"`: imports test harness utilities and environment.
- `check_prereq btrfs` and `check_global_prereq md5sum`: gate execution on required tools.
- `image=$(extract_image compress.raw.xz)`: decompresses fixture into a raw image path.
- `check_dump_tree(image, string)`: helper that runs:
  - `"$TOP/btrfs" inspect-internal dump-tree "$image" | grep -q "$string"`
  - Fails via `_fail` if expected marker is absent.
- Compression-type assertions:
  - `"extent compression 1 (zlib)"`
  - `"extent compression 2 (lzo)"`
  - `"extent compression 3 (zstd)"`
- Superblock incompat assertion:
  - `"$TOP/btrfs" inspect-internal dump-super -f "$image" | grep -q COMPRESS_ZSTD`
- Restore path:
  - `restore_tmp=$(_mktemp_dir restore)`
  - `run_check "$TOP/btrfs" restore "$image" "$restore_tmp"`
- File-count check:
  - expects exactly `3` files in restore root.
- `check_md5(file, expect_md5)`: compares md5 digest to expected baseline.
- Baseline content digest:
  - `dd if=/dev/zero bs=1K count=200 | md5sum`
  - each restored file (`zlib`, `lzo`, `zstd`) must equal 200 KiB zeros.
- Cleanup:
  - removes temp restore dir and extracted image.

## Dependencies
- Harness functions/vars from `tests/common` (via `$TEST_TOP/common`): `extract_image`, `run_check`, `run_check_stdout`, `_mktemp_dir`, `_fail`.
- External commands: `btrfs`, `md5sum`, `grep`, `ls`, `wc`, `dd`, `cut`, `rm`.
- Fixture file: `compress.raw.xz` in same test directory.

## Integration Role
- This is a feature-regression test in `misc-tests/025-zstd-compression`.
- It combines metadata-level checks (`dump-tree`, `dump-super`) with payload-level validation (`restore` + digest), providing both structural and semantic coverage for zstd compatibility in prebuilt images.

## Risks
- `md5sum` is used for fixture equivalence; acceptable for deterministic test content but not cryptographic integrity.
- `ls -1 | wc -l` assumes flat restore root and no extra artifacts; harness/environment changes could affect count.
- Assertions rely on output text stability from `btrfs inspect-internal`; wording changes could break test without functional regression.
- No explicit trap-based cleanup; abrupt termination can leave temporary artifacts.

## Study Notes
- The script tests read/restore compatibility, not write-path compression behavior generation.
- Test design intentionally cross-validates three compression algorithms in one fixture, reducing setup overhead while broadening compatibility coverage.

