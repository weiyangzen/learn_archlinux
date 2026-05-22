# Research: `sources/base-system/btrfs-progs/tests/fsck-tests/061-out-of-order-inline-backref/btrfs_image.img.xz`

## Purpose
This is the compressed test fixture consumed by the fsck regression script in the same directory. It represents a crafted Btrfs metadata image intended to trigger detection of out-of-order inline backref items.

## Metadata / Provenance
- Path: `sources/base-system/btrfs-progs/tests/fsck-tests/061-out-of-order-inline-backref/btrfs_image.img.xz`
- File size: `2264` bytes (compressed)
- Type: `XZ compressed data, checksum CRC64`
- XZ stream details:
- Streams: `1`
- Blocks: `1`
- Uncompressed size: `4096` bytes
- Compression ratio: about `0.553`
- Checksum: `CRC64`
- Directory context: paired directly with executable regression script `test.sh` in `fsck-tests/061-out-of-order-inline-backref/`.

## Dependencies
- Requires test harness support for handling `.img.xz` fixtures during `check_all_images` execution.
- Consumed by `btrfs check` invocation in `test.sh` through harness iteration.

## Integration Role
- Serves as deterministic corrupted input for a single regression scenario in btrfs-progs fsck tests.
- Keeps fixture small (4 KiB uncompressed), reducing test I/O overhead while preserving a reproducer for metadata ordering corruption.

## Risks
- Binary fixture is opaque without specialized Btrfs metadata tooling; intent depends on filename/comments in `test.sh`.
- If harness decompression behavior changes, fixture discovery/use could regress silently.
- Small handcrafted images can become stale if checker logic evolves and expected failure mode changes.

## Study Notes
- This file should be treated as a canonical reproducer artifact, not a generated-by-test transient.
- Any fixture replacement should preserve corruption semantics and keep the paired script assertion valid.
