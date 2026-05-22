# Research: sources/base-system/btrfs-progs/tests/fsck-tests/014-no-extent-info/no_extent.raw.xz

## Purpose
Compressed raw Btrfs filesystem image used as crafted corruption input for fsck test case `014-no-extent-info`.

## Important symbols/config
- Format: `XZ compressed data, checksum CRC64`.
- Size: `28084` bytes compressed.
- `sha256`: `87ac2aad2d90bc95c56ca1850620651bd3a9bced8ba1781340713d10a25a300e`.
- `xz -l` reports one stream/block, expanding to `128.0 MiB` (`134217728` bytes).
- Decompressed image identified as `BTRFS Filesystem sectorsize 4096, nodesize 16384, leafsize 16384, UUID=aeee7297-37a4-4547-a8a9-7b870d58d31f, 1 devices`.

## Dependencies
- Consumed by `check_all_images()` via `extract_image()` in `sources/base-system/btrfs-progs/tests/common`.
- `extract_image()` for `*.raw.xz` does: `xz --decompress --keep --force`, then renames the produced `.raw` to `.raw.restored`.
- Then `check_image()` runs `btrfs check`, `btrfs check --repair --force`, and post-repair verification.

## Integration role
- Core test payload for `014-no-extent-info` when `fsck-tests.sh` iterates directories and applies generic type-1 image checks.
- Fits the “raw filesystem image” path (not `btrfs-image` meta-dump), so restore-from-`btrfs-image` step is bypassed.

## Risks
- High expansion ratio means disk-space-sensitive environments may fail transiently during decompression.
- Any bit-level modification can invalidate intended corruption characteristics and produce false negatives/positives.
- Tooling assumptions require `xz` availability and working sparse-file handling.

## Study notes
- The tiny compressed size versus 128 MiB uncompressed indicates heavy sparsity/zero regions, typical for crafted fs images.
- This artifact is deterministic test data; provenance should be tracked by checksum rather than content inspection alone.
