# Research: sources/base-system/btrfs-progs/tests/fsck-tests/065-valid-log-tree/compressed.img.xz

## Purpose
Binary test fixture for fsck test `065-valid-log-tree`. This variant appears to represent a valid log-tree case involving compressed extents/items, ensuring `btrfs check` accepts the image without false alarms.

## Important Metadata
- Path: `sources/base-system/btrfs-progs/tests/fsck-tests/065-valid-log-tree/compressed.img.xz`
- Container type: XZ compressed data (CRC64)
- Size (compressed): 1316 bytes
- Size (uncompressed): 185344 bytes (181.0 KiB)
- SHA-256: `3a59f953e1ed369e914802c1aaf42ed70793c7cc63586f7a0d0cb47830d1b67a`
- Integrity check: `xz -t` passes
- Content signal: decompressed stream contains Btrfs superblock magic marker `_BHRfS_M`

## Dependencies
- Picked up by `check_all_images` from `test.sh` directory scan.
- Extraction and per-image lifecycle are provided by common harness logic (`extract_image`, temporary restored image cleanup).
- Final verification command path is `run_check "$TOP/btrfs" check <image>`.

## Integration Role
Acts as one scenario in a multi-image regression set for valid log-tree acceptance behavior. Together with `already-present` and `hole`, it broadens coverage of legal but non-trivial log-tree layouts.

## Risks
- Filename-driven semantics; exact internal compressed-log representation is not self-documenting.
- Tight coupling to checker behavior at a specific point in time; future checker strictness changes can flip expected result.
- Binary artifact provenance is not embedded beyond repository history.

## Study Notes
- When triaging future failures, compare this fixture’s `btrfs check` output with other two fixtures to isolate logic related to compressed data handling.
- Keep hash stable in CI/review to detect unintended fixture drift.
