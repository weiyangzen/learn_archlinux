# Research: sources/base-system/btrfs-progs/tests/fsck-tests/070-missing-inode-ref/default.img.xz

## Purpose
Compressed btrfs-image test artifact for fsck case `070-missing-inode-ref`. It provides a prebuilt filesystem state used by generic fsck test flow (`check -> repair -> recheck`).

## Important Symbols / Config
- Filename/format: `default.img.xz` (`.img` metadata dump compressed with XZ).
- Local file type: `XZ compressed data, checksum CRC64`.
- `xz --list --verbose`:
  - Compressed size: `2092 B`
  - Uncompressed size: `4096 B`
  - Streams: `1`, Blocks: `1`, Check: `CRC64`
- In harness, `.img.xz` is recognized by `extract_image()` in `tests/common`.

## Dependencies
- Test harness components:
  - `sources/base-system/btrfs-progs/tests/fsck-tests.sh` (Type-1 image-based test path).
  - `sources/base-system/btrfs-progs/tests/common::check_all_images()` (discovers `*.img.xz`).
  - `sources/base-system/btrfs-progs/tests/common::extract_image()` (decompresses `.xz`, restores via `btrfs-image -r` to `.restored`).
  - `sources/base-system/btrfs-progs/tests/common::check_image()` (`btrfs check`, `--repair --force`, then verify clean state).
- Toolchain/runtime dependencies: `xz`, `btrfs-image`, `btrfs` binaries.

## Integration Role
- Primary data payload of case `070-missing-inode-ref`; no `test.sh` exists in the case directory, so generic image pipeline is used.
- Together with `.lowmem_repairable`, participates in lowmem repair validation when invoked via lowmem override.

## Risks
- Binary, non-human-readable fixture: intent details are implicit in filename/case context rather than self-describing content.
- Any bit-level drift changes expected fsck behavior and could cause false regressions or loss of bug coverage.
- Requires compatible `btrfs-image` restore behavior; version/toolchain mismatches may alter reproducibility.

## Study Notes
- Metadata verified locally: regular file, mode `-rw-r--r--`, size `2092`, mtime `May 22 12:21:01 2026`.
- Directory context (`070-missing-inode-ref`) and harness conventions indicate this artifact targets missing inode reference corruption handling.
