# Research: sources/base-system/btrfs-progs/tests/convert-tests/020-refuse-needs-recovery/ext4.raw.xz

## Purpose
Binary test fixture used by the btrfs-convert test case `020-refuse-needs-recovery`. It provides a prebuilt ext4 image that is intentionally marked unclean (`needs_recovery`) so conversion must be rejected.

## File Metadata / Provenance
- Path: `sources/base-system/btrfs-progs/tests/convert-tests/020-refuse-needs-recovery/ext4.raw.xz`
- Size: `1244` bytes (compressed)
- Type: `XZ compressed data, checksum CRC64`
- Compression listing: `1` stream, `1` block, uncompressed size `4096.0 KiB`
- Directory context: stored alongside `test.sh` in the same test directory.

## Important Content Characteristics
- This is not source code; it is a deterministic fixture image archive.
- Uncompressed payload is a 4 MiB raw filesystem image expected to be mounted/inspected as a block-image file by test helpers.

## Dependencies
- Consumed by test harness logic invoked via `check_all_images` in sibling `test.sh`.
- Requires tooling in broader test environment (`btrfs-convert`, `dumpe2fs`, loop/test-device helpers) to validate behavior against this image.

## Integration Role
- Acts as the negative-case input for convert-tests: verifies `btrfs-convert` refuses ext images needing journal recovery.
- Supports regression protection against accidental conversion of unclean ext filesystems.

## Risks
- If fixture bits drift (or image is regenerated incorrectly), test intent breaks silently or asserts wrong behavior.
- Binary fixture is opaque in normal review; provenance and expected feature flags should be preserved in adjacent docs/tests.

## Study Notes
- The expected ext4 feature bit (`needs_recovery`) is validated in `test.sh` before running conversion.
- Because the fixture is compressed and tiny, it is optimized for repository storage while still providing a realistic raw filesystem input.
