# Research: sources/base-system/btrfs-progs/tests/fsck-tests/036-bad-dev-extents/over_dev_boundary.img.xz

## Purpose
Compressed test fixture image used by the Btrfs `fsck-tests/036-bad-dev-extents` case. It provides a hand-crafted minimal filesystem image that should trigger `btrfs check` failure for device-extents crossing device boundary.

## File Metadata / Provenance
- Path: `sources/base-system/btrfs-progs/tests/fsck-tests/036-bad-dev-extents/over_dev_boundary.img.xz`
- Size: `1640` bytes (compressed)
- Type: `XZ compressed data, checksum CRC64`
- XZ layout: `1` stream, `1` block, uncompressed size `3072` bytes, ratio `0.534`
- Directory context: colocated with `test.sh` in a focused fsck regression case folder.

## Important Technical Notes
- This is binary fixture data, not executable code.
- `test.sh` invokes `btrfs check` against this image through the fsck test harness (`check_all_images`), so image naming/placement is part of harness discovery.
- Short hex preview of decompressed content confirms a tiny structured binary payload (3 KiB) consistent with intentionally minimized corruption testcase input.

## Dependencies and Integration Role
- Consumed by: `sources/base-system/btrfs-progs/tests/fsck-tests/036-bad-dev-extents/test.sh`
- Runtime dependency: Btrfs test framework utilities from `$TEST_TOP/common` and the `$TOP/btrfs` binary.
- Integration role: regression sentinel ensuring invalid device extent geometry is detected by filesystem checker.

## Risks
- If renamed/moved, `check_all_images` may stop discovering it, silently reducing test coverage.
- If recompressed/rebuilt incorrectly, corruption semantics could change and produce false-pass or false-fail behavior.
- Binary fixtures are opaque in review; accidental mutation is hard to detect without checksum/behavior checks.

## Study Notes
- The test comment (in `test.sh`) says this image encodes a historical DUP-chunk allocator bug where extents can exceed device boundary while other accounting still appears valid.
- Because it is intentionally malformed but internally "plausible", this fixture tests deep consistency checks rather than superficial metadata validation.
