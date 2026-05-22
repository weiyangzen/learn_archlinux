# Research: `bad_extent_item_gen_for_data.img.xz`

## Source
- Path: `sources/base-system/btrfs-progs/tests/fsck-tests/044-invalid-extent-item-generation/bad_extent_item_gen_for_data.img.xz`
- File kind: binary (`XZ compressed data`, CRC64)
- Size: 1,916 bytes (compressed)
- SHA-256: `b2dfa0d6107aecb58a6b522e5c04660fc85bf94f7422083fc9225a4f1869e659`

## Purpose
This artifact is a crafted fsck test image input for btrfs-progs test case `044-invalid-extent-item-generation`. It is intended to trigger `btrfs check` corruption detection on metadata related to extent-item generation for data extents, then allow repair validation.

## Important Symbols / Config / Encoded Properties
- Container format: XZ stream, single stream/single block, CRC64 integrity check.
- `xz -lv` metadata:
  - Uncompressed size: 3,072 bytes
  - Compressed size: 1,916 bytes
- Test harness behavior is controlled externally by `tests/common` and `tests/fsck-tests.sh`:
  - `extract_image()` recognizes `.img.xz`, decompresses to `.img`, then restores with `btrfs-image -r` to `*.restored`.
  - `check_image()` expects initial `btrfs check` failure, then runs `btrfs check --repair --force`, then a clean `btrfs check`.
  - `BTRFS_PROGS_DEBUG_STRICT_CHUNK_ALIGNMENT=y` is exported during checking.

## Dependencies
- Runtime tools in the test framework: `btrfs`, `btrfs-image`, `btrfs-corrupt-block`, `btrfstune`, `xz`.
- Scripts/functions: `tests/fsck-tests.sh`, `tests/common` (`check_all_images`, `extract_image`, `check_image`).

## Integration Role
- This file is a Type-1 fsck test input (directory has no `test.sh`).
- `fsck-tests.sh` iterates test directories and calls `check_all_images` for image-only cases; this file is auto-discovered by extension pattern `*.img.xz` and processed in sorted order.
- It contributes regression coverage ensuring invalid extent-item generation in data context is detected and repairable by `btrfs check`.

## Risks
- Binary fixture opacity: semantic intent is inferred from filename and harness behavior, not self-describing content.
- Small crafted images can be sensitive to parser behavior changes across btrfs-progs versions.
- If `xz`/`btrfs-image` behavior changes, extraction/restore steps could fail independently of fsck logic.

## Study Notes
- Direct decoding of the decompressed payload (`3,072` bytes) reports generic `data`; structure is not human-readable without btrfs-image/internal decoding tooling.
- Surrounding case directory contains only two image fixtures (data vs tree-block variants), indicating targeted A/B corruption coverage for extent-item generation paths.
