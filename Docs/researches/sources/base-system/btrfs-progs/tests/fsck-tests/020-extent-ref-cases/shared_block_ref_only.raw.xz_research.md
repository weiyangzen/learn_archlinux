# Research: sources/base-system/btrfs-progs/tests/fsck-tests/020-extent-ref-cases/shared_block_ref_only.raw.xz

## Purpose
Binary test fixture for fsck extent-reference validation, specifically the "shared block ref only" case mentioned by filename. It is consumed by the directory-level `check_all_images` flow in `test.sh`.

## Metadata / Provenance
- Path: `sources/base-system/btrfs-progs/tests/fsck-tests/020-extent-ref-cases/shared_block_ref_only.raw.xz`
- Size: 217,204 bytes (compressed)
- File type: XZ compressed data (CRC64)
- SHA-256: `6d62f27dea348f633b16d2544280d222d1097e5f96c3cb5bccde039f1d28b6cb`
- XZ stream details: 1 stream / 1 block, uncompressed size 134,217,728 bytes (128 MiB)
- Decompressed probe:
  - First bytes are zero-filled.
  - At offset `0x10000`, content matches a Btrfs superblock layout and includes `_BHRfS_M`-style magic bytes (`5f 42 48 52 66 53 5f 4d ...`).

## Important Symbols / Config
- Naming pattern indicates backref mode under test: `shared_block_ref_only`.
- Suffix `.raw.xz` means `extract_image()` will decompress then move to `.raw.restored` before `btrfs check`.

## Dependencies
- `test.sh` (`check_all_images`) discovers this file via `*.raw.xz` glob.
- `tests/common:extract_image()` uses `xz --decompress`.
- `tests/common:check_all_images()` passes restored image to `check_image()` -> `run_check "$TOP/btrfs" check <image>`.

## Integration Role
Provides a large raw filesystem image fixture for regression coverage of shared block reference handling in `btrfs check`.

## Risks
- Opaque binary fixture: semantic intent is mostly filename-driven unless decoded with deeper Btrfs tooling.
- Heavy uncompressed footprint (128 MiB) increases CI I/O time when repeatedly restored.
- Any accidental recompression or byte drift invalidates historical regression behavior.

## Study Notes
- This fixture complements similarly named `.img` and reloc-tree fixtures in the same directory.
- Because it is `.raw.xz`, this case exercises decompression and direct raw-check path (not only metadump restore).
