# Research: `dev_and_super_mismatch_unaligned.raw.xz`

## Source
- Path: `sources/base-system/btrfs-progs/tests/fsck-tests/028-unaligned-super-dev-sizes/dev_and_super_mismatch_unaligned.raw.xz`
- Manifest size: 21536 bytes
- Local type: XZ compressed data (CRC64)
- XZ metadata: 1 stream, 1 block, compressed 21.0 KiB, uncompressed 128.0 MiB (134219776 bytes)

## Purpose
This file is a fixture image for a Btrfs fsck test case. It encodes a filesystem/device state where the superblock `total_bytes` does not align with the underlying device size, specifically in an unaligned-size scenario.

## Important Data Characteristics
- Binary artifact; no source-level symbols.
- Provides deterministic input for repair/validation paths in Btrfs tooling.
- Compressed for repository storage efficiency; expanded at test runtime by harness helpers.

## Dependencies
- Consumed by `test.sh` in the same directory via `extract_image`.
- Requires test harness support from `tests/common` (`source "$TEST_TOP/common"`) to restore image to a test block device/file.
- Runtime dependency on Btrfs tools (`btrfs rescue fix-device-size`, `btrfs check`) for behavioral validation.

## Integration Role
This fixture is the core state carrier for fsck test `028-unaligned-super-dev-sizes`. The script performs repair attempts and post-repair checks against this image to validate:
- initial detection/fix behavior,
- idempotency (second fix run should report no issue),
- ability to pass `btrfs check` and mount after repair.

## Risks
- If binary fixture content changes silently, test semantics can drift while script remains unchanged.
- Architecture/tool-version differences in Btrfs repair behavior can make expectations brittle.
- Corruption during transfer/storage would invalidate test outcomes; CRC64 helps container integrity but not logical fixture intent.

## Study Notes
- Treat this as a golden regression input tied to one specific metadata inconsistency pattern.
- For deeper debugging, decompress and inspect with Btrfs forensic tools in an isolated environment; do not edit fixture in-place unless test intent is being intentionally revised.
