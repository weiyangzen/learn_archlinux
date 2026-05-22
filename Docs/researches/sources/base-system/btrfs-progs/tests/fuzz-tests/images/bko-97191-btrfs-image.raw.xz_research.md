# Research: bko-97191-btrfs-image.raw.xz

## Purpose
Binary payload for bug 97191 heap-corruption/overflow behavior in userspace traversal.

## Metadata / Provenance
- Path: `sources/base-system/btrfs-progs/tests/fuzz-tests/images/bko-97191-btrfs-image.raw.xz`
- Size: `7076` bytes (compressed)
- Type: `XZ compressed data, checksum CRC64`
- XZ structure: `1` stream, `1` block
- Decompressed size: `16896000` bytes
- Integrity check: `xz -t` passed (`ok`)

## Surrounding Context
- Paired with detailed text trace showing invalid writes/reads near `btrfs_search_slot`.
- Belongs to same vulnerability family as 97271.

## Dependencies
- Used by checker/open paths that traverse chunk/tree metadata.

## Integration Role
- Regression sample for path-index and structure-bound validation.

## Risks
- Can corrupt heap metadata in vulnerable tools, causing allocator crashes.

## Study Notes
- Effective target for ASan/valgrind-based CI regression checks.
