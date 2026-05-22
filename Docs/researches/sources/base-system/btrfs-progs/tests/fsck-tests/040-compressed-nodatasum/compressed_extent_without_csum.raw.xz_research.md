# Research: sources/base-system/btrfs-progs/tests/fsck-tests/040-compressed-nodatasum/compressed_extent_without_csum.raw.xz

## Purpose
This file is a crafted Btrfs filesystem test image used by fsck test case `040-compressed-nodatasum`. It encodes an invalid on-disk state: a compressed file extent without checksum coverage, which `btrfs check` should reject.

## File Metadata And Provenance
- Path: `sources/base-system/btrfs-progs/tests/fsck-tests/040-compressed-nodatasum/compressed_extent_without_csum.raw.xz`
- Size: `21996` bytes (compressed)
- Type: `XZ compressed data, checksum CRC64`
- XZ stream info:
- Streams: `1`
- Blocks: `1`
- Compressed size: `21.5 KiB`
- Uncompressed size: `128.0 MiB` (`134217728` bytes)
- SHA-256: `edbefee9356e5a56722ccade96f0d193957b486d4eb41e75931a35332a4e5058`

## Important Symbols/Config
No source symbols are present (binary artifact). The key “configuration” is the intentionally malformed filesystem state inside the decompressed raw image.

## Dependencies
- Consumed by the fsck test harness via `check_all_images` in the sibling `test.sh`.
- Requires Btrfs test framework conventions from `tests/common` (image discovery/decompression/mount-check workflow).
- Requires `btrfs check` behavior to validate compressed extent/csum invariants.

## Integration Role
Acts as a regression fixture in the `btrfs-progs` fsck test suite. It provides deterministic repro data for a historical kernel/filesystem integrity bug path involving `NODATASUM` plus compression.

## Risks
- Binary fixture is opaque; accidental replacement can silently invalidate coverage intent.
- Extreme compression ratio (21.5 KiB -> 128 MiB) can hide meaningful logical changes from size-only review.
- If future on-disk validation rules evolve, expected failure mode/message could drift while fixture remains static.

## Study Notes
- Nearby suite context (`tests/fsck-tests`) contains many numbered corruption fixtures; this file follows that pattern.
- The sibling script indicates the rationale: compressed extents without checksums can permit corruption paths that are not safely detectable at read/decompress time.
- Useful next inspection (outside this task): decompress and inspect Btrfs metadata structures to map exact offending inode/extent.
