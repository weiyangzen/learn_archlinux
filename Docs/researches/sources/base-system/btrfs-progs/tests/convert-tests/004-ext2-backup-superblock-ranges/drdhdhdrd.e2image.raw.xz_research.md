# Research: `drdhdhdrd.e2image.raw.xz`

## Source File
- Path: `sources/base-system/btrfs-progs/tests/convert-tests/004-ext2-backup-superblock-ranges/drdhdhdrd.e2image.raw.xz`
- Type: binary fixture (`XZ compressed data`, CRC64)
- Size: 84,564 bytes (compressed)
- SHA256: `c4fd05d69f34e429cdbf63acbed2fa65883a56e3779b23000971f0f2ee275a0e`

## Purpose
This file is a prebuilt ext2 image fixture used by btrfs-progs convert test case `004-ext2-backup-superblock-ranges`. The test harness comment states these fixtures are designed to stress backup-superblock migration logic during `btrfs-convert`.

## Important Symbols / Config Signals
- Fixture filename: `drdhdhdrd.e2image.raw.xz` (variant naming indicates a specific crafted layout pattern).
- Uncompressed payload metadata (`xz -l`): `512.0 MiB` raw image.
- Decompressed file signature: `Linux rev 1.0 ext2 filesystem data` with UUID `2de7d34c-b439-4ca4-975d-395fb5428d51`.
- Ext superblock magic check at offset `1080` (1024 + 56): `0xEF53` (valid ext-family superblock marker).

## Dependencies
Consumed by the directory’s `test.sh` via `check_all_images`, with runtime prerequisites:
- `btrfs-convert`
- `btrfs`
- `e2fsck`
- `xzcat`

## Integration Role
Within `tests/convert-tests/004-ext2-backup-superblock-ranges/test.sh`, each fixture is:
1. fsck-checked as ext2 (`e2fsck -n -f`)
2. Converted to btrfs (`btrfs-convert`)
3. Validated (`btrfs check`, `dump-super`)
4. Mounted and ext2 rollback image re-checked (`ext2_saved/image`)
5. Rolled back (`btrfs-convert -r`) and fsck-checked again

This fixture is one variant in that matrix, intended to catch migration edge cases (assertions, inode-copy failures, extent discontinuity/overlap, rollback failures).

## Risks
- Binary fixture corruption/replacement would silently reduce edge-case coverage.
- Re-generating fixtures without preserving precise geometry/backup-superblock placement can invalidate regression intent.
- Very high compression ratio for sparse/ext2 image means tooling differences in decompression/stream handling can mask issues if not validated.

## Study Notes
- Treat this as immutable test data, not source to edit.
- If future debugging needs deeper provenance, inspect with ext filesystem tools on a copy (`dumpe2fs`, `debugfs`) after decompression.
