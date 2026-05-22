# Research: `drdhdhrh.e2image.raw.xz`

## Source File
- Path: `sources/base-system/btrfs-progs/tests/convert-tests/004-ext2-backup-superblock-ranges/drdhdhrh.e2image.raw.xz`
- Type: binary fixture (`XZ compressed data`, CRC64)
- Size: 84,568 bytes (compressed)
- SHA256: `f4113f1a4d6a81af298af674545ac3f51631e6490987f8e2ebc39ec7aea9c92b`

## Purpose
Crafted ext2 image input for btrfs-progs convert test `004-ext2-backup-superblock-ranges`, specifically for validating robust backup-superblock migration during ext2->btrfs conversion and rollback.

## Important Symbols / Config Signals
- Fixture variant name: `drdhdhrh` (one of several pattern-coded image layouts).
- `xz -l` reports a `512.0 MiB` uncompressed raw image.
- Decompressed signature: `Linux rev 1.0 ext2 filesystem data`.
- Embedded ext2 UUID: `89a241e1-cf0e-445e-8f3f-ad32a9440878`.
- Superblock magic at expected location offset `1080`: `0xEF53`.

## Dependencies
Indirectly exercised by `test.sh` (`check_all_images`) with tool dependencies:
- `btrfs-convert` and `btrfs` binaries under test tree
- system `e2fsck`
- `xzcat` for image extraction in common test flow

## Integration Role
Participates as one scenario in a multi-image regression set. The harness validates:
- pre-convert ext2 consistency
- post-convert btrfs integrity
- mount + saved ext2 image consistency
- rollback correctness and final ext2 consistency

Its role is not standalone functionality, but deterministic test coverage for a known fragile conversion area.

## Risks
- Substituting or mutating this binary can produce false confidence by removing the intended edge pattern.
- UUID differences across fixtures imply independent filesystems; accidental dedup/copy-over between variants would collapse scenario diversity.
- Binary artifacts are difficult to review in code diffs; hash tracking is essential for provenance.

## Study Notes
- Keep alongside sibling fixtures and `test.sh`; value comes from grouped execution.
- For investigation, decompress to temporary storage only, preserving original compressed artifact checksums.
