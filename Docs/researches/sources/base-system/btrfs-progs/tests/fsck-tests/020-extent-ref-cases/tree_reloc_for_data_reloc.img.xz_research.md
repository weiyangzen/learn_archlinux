# Research: sources/base-system/btrfs-progs/tests/fsck-tests/020-extent-ref-cases/tree_reloc_for_data_reloc.img.xz

## Purpose
Compressed binary fixture for reloc-tree backreference behavior in a data-relocation context (`data_reloc` by filename).

## Metadata / Provenance
- Path: `sources/base-system/btrfs-progs/tests/fsck-tests/020-extent-ref-cases/tree_reloc_for_data_reloc.img.xz`
- Size: 2,112 bytes (compressed)
- File type: XZ compressed data (CRC64)
- SHA-256: `334383e1b11631be7cc599df512ca0110b5778f0ad76fcef7d7074113d15c48d`
- XZ stream details: uncompressed size 4,096 bytes (single block)
- Decompressed probe:
  - Starts with `8b 66 95 72 e2 25 5c bd ...` and is largely non-printable binary.

## Important Symbols / Config
- Name indicates scenario: reloc tree reference path for data-reloc tree.
- `.img.xz` route in harness: decompress to `.img`, then restore with `btrfs-image -r`, then run `btrfs check`.

## Dependencies
- Collected by `check_all_images` (`*.img.xz`).
- Requires `xz` and `btrfs-image` in `extract_image()` path.
- Final validation via `run_check "$TOP/btrfs" check`.

## Integration Role
Covers a rare backref class documented in `test.sh` comments: reloc-tree entries where backrefs can point to self and exist briefly.

## Risks
- Tiny synthetic fixture is highly specific; any bit-level change likely invalidates scenario semantics.
- Restore pipeline dependency can mask whether failure originates in fsck or image restoration.

## Study Notes
- Paired with `tree_reloc_for_fs_tree.img.xz` to ensure both reloc contexts are exercised.
