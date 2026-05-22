# Research: sources/base-system/btrfs-progs/tests/fsck-tests/020-extent-ref-cases/tree_reloc_for_fs_tree.img.xz

## Purpose
Compressed binary fixture for reloc-tree backreference handling in an FS-tree context (`fs_tree` variant).

## Metadata / Provenance
- Path: `sources/base-system/btrfs-progs/tests/fsck-tests/020-extent-ref-cases/tree_reloc_for_fs_tree.img.xz`
- Size: 2,424 bytes (compressed)
- File type: XZ compressed data (CRC64)
- SHA-256: `c9665e8fe3f76bcf8733267e1895fd535afa6f891617ad08ffc82f9b63683435`
- XZ stream details: uncompressed size 4,096 bytes (single block)
- Decompressed probe:
  - Starts with `8b 66 95 72 e2 25 5c bd ...`; non-printable binary payload.

## Important Symbols / Config
- Filename maps to reloc backref case for regular FS tree rather than data-reloc tree.
- `.img.xz` restoration path matches other metadump-style fixtures.

## Dependencies
- Discovered by `check_all_images` and restored by `extract_image()`.
- Requires toolchain path: `xz` + `btrfs-image -r` + `$TOP/btrfs check`.

## Integration Role
Provides complement to the data-reloc reloc-tree fixture, ensuring both reloc-tree flavors are checked in the same fsck sweep.

## Risks
- High coupling to fixture byte identity; no human-readable structure to review directly.
- Slightly larger compressed footprint than data-reloc variant suggests different metadata graph; mismatch risk if one fixture updates without the other.

## Study Notes
- Explicitly tied to the "reloc tree" special-case commentary in `test.sh`.
