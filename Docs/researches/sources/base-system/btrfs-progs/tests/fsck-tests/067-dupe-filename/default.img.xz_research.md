# Research: sources/base-system/btrfs-progs/tests/fsck-tests/067-dupe-filename/default.img.xz

## File Type and Provenance
- Path: `sources/base-system/btrfs-progs/tests/fsck-tests/067-dupe-filename/default.img.xz`
- Size: `1456` bytes
- Local type detection: `XZ compressed data, checksum CRC64`
- XZ container metadata:
  - Streams: `1`
  - Blocks: `1`
  - Compressed size: `1456 B`
  - Uncompressed size: `149.0 KiB`
  - Check type: `CRC64`

## Purpose
- Serves as the fsck test fixture image for case `067-dupe-filename` in `btrfs-progs` test suite.
- Intended to contain an on-disk state that triggers a duplicate-filename validation error when checked by `btrfs check`.

## Important Data Characteristics
- Binary compressed artifact; not human-readable source.
- Small compressed fixture with much larger uncompressed payload, consistent with a crafted filesystem image used by automated tests.

## Dependencies
- Consumed by the adjacent test harness script `test.sh` through the common fsck test framework (`check_all_images` in sourced common helpers).
- Requires tooling that can read/decompress `.xz` fixture images inside the test pipeline.

## Integration Role
- Provides deterministic input for regression coverage of duplicate filename detection logic in filesystem check routines.
- Works together with `test.sh`, which asserts that `btrfs check` must fail on this image.

## Risks
- If this fixture is regenerated incorrectly, the test may become flaky or stop exercising the intended corruption pattern.
- Compression/container damage would fail test setup before the actual fsck behavior is validated.
- Fixture semantics are opaque without generation notes; future maintainers may not know exact corruption layout.

## Study Notes
- Treat as a golden artifact: avoid editing directly unless also updating expected fsck behavior.
- If behavior changes in checker logic, compare against other fsck fixture patterns to decide whether this image still represents a valid duplicate-name corruption case.
