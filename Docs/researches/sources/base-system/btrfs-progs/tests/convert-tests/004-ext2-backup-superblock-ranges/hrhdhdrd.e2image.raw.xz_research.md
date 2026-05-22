# Research: `hrhdhdrd.e2image.raw.xz`

## Source File
- Path: `sources/base-system/btrfs-progs/tests/convert-tests/004-ext2-backup-superblock-ranges/hrhdhdrd.e2image.raw.xz`
- Type: binary fixture (`XZ compressed data`, CRC64)
- Size: 84,556 bytes (compressed)
- SHA256: `07f984e13cbd07fe031489cf12dfa68f4fb2b7dd910085f4ee342dd3da264394`

## Purpose
Binary ext2 image fixture used in btrfs-progs conversion regression test `004-ext2-backup-superblock-ranges`. It contributes a distinct backup-superblock placement/range pattern used to expose migration defects.

## Important Symbols / Config Signals
- Variant name: `hrhdhdrd`.
- Compression/container: single-stream `.xz` with CRC64 check.
- Uncompressed size from `xz -l`: `512.0 MiB`.
- Decompressed content recognized as `Linux rev 1.0 ext2 filesystem data`.
- ext2 UUID: `238d894c-8655-4b65-a88e-8da6b6a2dfb2`.
- Superblock magic at primary expected offset `1080`: `0xEF53`.

## Dependencies
Used through the test framework in the same folder:
- `test.sh` overrides `check_image()` and invokes `check_all_images`
- requires `btrfs-convert`, `btrfs`, `e2fsck`, and `xzcat` from test prerequisites

## Integration Role
Acts as fixture input in convert/validate/rollback lifecycle:
1. baseline ext2 fsck
2. `btrfs-convert`
3. btrfs integrity/superblock inspection
4. mounted rollback image ext2 fsck
5. rollback + ext2 fsck verification

Together with sibling fixtures, it validates convert behavior across multiple crafted ext2 layouts where backup superblock handling previously failed.

## Risks
- Loss of this variant narrows coverage for convert edge cases.
- Because this is compressed binary data, accidental corruption may be subtle unless checksums are monitored.
- Test reliability depends on harness behavior from shared test infrastructure (`common`); local changes there can alter observed outcomes without modifying this file.

## Study Notes
- Preserve this file as immutable fixture data.
- If triaging failures, compare behavior against sibling fixture variants to isolate range-specific migration bugs.
