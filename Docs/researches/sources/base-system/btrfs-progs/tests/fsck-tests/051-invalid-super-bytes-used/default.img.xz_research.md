# Research: sources/base-system/btrfs-progs/tests/fsck-tests/051-invalid-super-bytes-used/default.img.xz

## Purpose
Compressed test image input for fsck case `051-invalid-super-bytes-used`, used to validate `btrfs check` corruption detection and repair behavior for an invalid superblock `bytes_used` scenario.

## Metadata/provenance
- Path: `sources/base-system/btrfs-progs/tests/fsck-tests/051-invalid-super-bytes-used/default.img.xz`
- Size: `1060 bytes` (compressed)
- Type: `XZ compressed data, checksum CRC64`
- XZ structure: 1 stream, 1 block, uncompressed size `136192 bytes` (`133.0 KiB`), ratio `0.008`.
- Decompressed stream appears as generic binary (`file` reports `data`), with embedded Btrfs magic `_BHRfS_M` observed in byte/strings inspection.

## Important symbols/config
- Naming follows generic fsck test image discovery (`*.img.xz`) used by `check_all_images()`.
- `extract_image()` logic for `*.img.xz`:
  1. decompresses to `default.img`,
  2. restores filesystem image via `btrfs-image -r` to `default.img.restored`,
  3. hands restored image to `check_image()`.

## Dependencies
- Test harness: `sources/base-system/btrfs-progs/tests/fsck-tests.sh` (type-1 directory auto-processing).
- Common helpers: `sources/base-system/btrfs-progs/tests/common` (`extract_image`, `check_all_images`, `check_image`).
- Runtime tools: `xz`, `btrfs-image`, `btrfs` binaries.

## Integration role
- Primary artifact for this case; no local `test.sh` exists, so generic fsck flow is used.
- Processed in sorted directory order by `fsck-tests.sh` and validated by:
  - expected corruption detection (`btrfs check` must fail first),
  - repair pass (`btrfs check --repair --force`),
  - final clean check.
- Lowmem repair eligibility is controlled by sibling `.lowmem_repairable` marker.

## Risks
- Binary fixture is opaque; semantic drift can occur if regenerated without versioned provenance notes.
- Tiny compressed size with very high compression ratio suggests metadata-heavy crafted content; accidental edits can invalidate the test intent.
- If `xz`/`btrfs-image` behavior changes, restore path may fail despite unchanged fixture bytes.

## Study notes
- The fixture fits a repeated pattern used by adjacent fsck tests with prebuilt corrupted images.
- Embedded `_BHRfS_M` indicates Btrfs-structured content inside decompressed payload, consistent with btrfs-image metadata dump workflows.
