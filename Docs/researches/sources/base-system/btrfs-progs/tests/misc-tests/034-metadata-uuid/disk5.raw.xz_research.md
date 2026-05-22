# Research: `sources/base-system/btrfs-progs/tests/misc-tests/034-metadata-uuid/disk5.raw.xz`

## File classification
- Path: `sources/base-system/btrfs-progs/tests/misc-tests/034-metadata-uuid/disk5.raw.xz`
- Type: XZ-compressed binary disk image (`CRC64` checked stream)
- Size: `78348` bytes compressed
- Uncompressed payload size: `524288000` bytes (500 MiB)
- SHA-256: `7067bac88e94ef393d02a9cde1c02557161df01b2de4cd558ab153a853e7835f`

## Purpose and integration role
- Fixture for multi-device metadata UUID/FSID-change recovery behavior in `test.sh`.
- Used in paired tests with `disk6.raw.xz`:
  - `failure_recovery "./disk5.raw.xz" "./disk6.raw.xz" check_multi_fsid_change`
  - `failure_recovery "./disk6.raw.xz" "./disk5.raw.xz" check_multi_fsid_change`
- Script comments define `disk5` as a device that completed FSID changes more than once.

## Dependencies and runtime context
- Processed through test helper flow: decompression (`extract_image`), loop attach (`losetup`), scan/transition (`btrfstune -m`), and verification (`dump-super` checks).
- Works jointly with `check_inprogress_flag` and `check_completed` via `check_multi_fsid_change`.

## Risks and study notes
- Interpretation depends on expected invariants in script comments rather than human-readable metadata in this repository.
- Cross-device ordering is explicitly tested; fixture must remain coherent with `disk6` across both scan orders.
- Useful for regression detection around interrupted/repeated FSID transitions in Btrfs metadata UUID upgrade paths.
