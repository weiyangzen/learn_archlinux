# Research: superblock-stripsize-bogus.raw.xz

## Purpose
Binary fuzz image for superblock stripe-size corruption scenario linked to kernel warning traces.

## Metadata / Provenance
- Path: `sources/base-system/btrfs-progs/tests/fuzz-tests/images/superblock-stripsize-bogus.raw.xz`
- Size: `41512` bytes (compressed)
- Type: `XZ compressed data, checksum CRC64`
- XZ structure: `1` stream, `1` block
- Decompressed size: `268435456` bytes
- Integrity check: `xz -t` passed (`ok`)

## Surrounding Context
- Paired text report (`superblock-stripsize-bogus.raw.txt`) includes warning in `btrfs_tree_lock`.
- Larger decompressed image than many `bko-*` cases, suitable for superblock/chunk-array edge conditions.

## Dependencies
- Used by Btrfs parser/mount/check code paths reading superblock + system chunk metadata.

## Integration Role
- Regression payload for superblock stripsize validation and lock-path resilience under corruption.

## Risks
- Can surface warning/crash behavior in vulnerable kernels/tools.

## Study Notes
- Keep with associated log trace to preserve interpretation of expected warning signature.
