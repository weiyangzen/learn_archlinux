# Research: bko-97271-btrfs-image.raw.xz

## Purpose
Binary crafted image for bug 97271 out-of-bounds `p->nodes[level]` write.

## Metadata / Provenance
- Path: `sources/base-system/btrfs-progs/tests/fuzz-tests/images/bko-97271-btrfs-image.raw.xz`
- Size: `6580` bytes (compressed)
- Type: `XZ compressed data, checksum CRC64`
- XZ structure: `1` stream, `1` block
- Decompressed size: `16896000` bytes
- Integrity check: `xz -t` passed (`ok`)

## Surrounding Context
- Companion text explicitly ties image to `btrfs_search_slot` level bounds bug.
- In same early crafted-image family as 96971/970xx/971xx.

## Dependencies
- Exercised by B-tree search operations in userspace check/open flows.

## Integration Role
- Canonical corpus member for level-index validation tests.

## Risks
- Heap corruption and crash behavior in vulnerable versions.

## Study Notes
- Strong, minimal repro payload for verifying defensive bounds checks around tree levels.
