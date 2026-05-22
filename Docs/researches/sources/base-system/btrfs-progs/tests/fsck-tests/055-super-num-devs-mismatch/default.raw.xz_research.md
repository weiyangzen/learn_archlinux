# Research: sources/base-system/btrfs-progs/tests/fsck-tests/055-super-num-devs-mismatch/default.raw.xz

## Purpose
`default.raw.xz` is a compressed raw Btrfs filesystem fixture for fsck test case `055-super-num-devs-mismatch`. It is intended to feed the generic fsck image pipeline and validate that `btrfs check` detects and repairs a superblock/device-count mismatch scenario.

## File Provenance and Metadata
- Path: `sources/base-system/btrfs-progs/tests/fsck-tests/055-super-num-devs-mismatch/default.raw.xz`
- Size: `21976` bytes
- Type: `XZ compressed data (CRC64)`
- SHA-256: `fc1bd0ff5084148329ad27acf38cc2a5031c46beab184eb4403b53b6797b4471`
- XZ stream stats: `1 stream`, `1 block`, compressed `21.5 KiB`, uncompressed `128.0 MiB`, ratio `0.000`
- Directory context: this test directory contains only this fixture (no custom `test.sh`), so it is a Type-1 generic image test.

## Important Symbols and Config Touchpoints
This binary file exports no source symbols. Its behavior is defined by test harness logic:
- `tests/fsck-tests.sh`: discovers per-case directories and calls `check_all_images` when no `test.sh` exists.
- `tests/common`:
  - `extract_image()` handles `*.raw.xz` via `xz --decompress --keep --force`, then renames to `*.restored`.
  - `check_image()` runs `btrfs check` (must fail first), then `btrfs check --repair --force`, then validates clean check output.
  - `BTRFS_PROGS_DEBUG_STRICT_CHUNK_ALIGNMENT=y` is exported during checks, so this fixture is evaluated under strict chunk-alignment diagnostics.

## Dependencies
- Runtime tools: `xz`, `btrfs`, `btrfs-image`, `btrfs-corrupt-block`, `btrfstune` (prereq checks in `fsck-tests.sh`).
- Harness files: `tests/fsck-tests.sh` and shared `tests/common` functions.
- Environment: test runner writes to `fsck-tests-results.txt`; decompression and restore happen in-place in test workspace.

## Integration Role
Within the fsck suite, this fixture is one numbered corruption case among many. Because there is no per-case script, it relies entirely on the common generic workflow:
1. Discover `default.raw.xz` via `check_all_images()`.
2. Decompress and materialize `default.raw.restored`.
3. Run detect/repair/recheck cycle with `btrfs check`.
4. Remove temporary restored image.

## Risks
- Large logical image (`128 MiB`) extracted from tiny compressed input can still affect disk/temp usage when many cases run in parallel.
- Test outcome can vary if local `btrfs` tooling behavior changes (message formats and repair behavior are version-sensitive).
- In-place decompression and temporary file handling (`--keep --force`) can overwrite prior leftovers if test reruns are interrupted.
- Corruption-fixture assumptions are opaque without decoding raw filesystem structures; regressions may be hard to triage from artifact alone.

## Study Notes
- This file is binary/compressed; semantic intent is inferred from path naming plus harness behavior rather than readable inline content.
- The case name `055-super-num-devs-mismatch` strongly indicates superblock `num_devices` inconsistency as the targeted fsck condition.
- For deeper debugging, practical next step is to unpack to `*.restored` and inspect superblocks/chunks with `btrfs inspect-internal` in a controlled local test run.
