# Research: sources/base-system/btrfs-progs/tests/fsck-tests/065-valid-log-tree/hole.img.xz

## Purpose
Binary test fixture for fsck test `065-valid-log-tree`. This variant is named "hole" and likely models a valid log-tree involving sparse/hole file extents, used to guard against false-positive corruption reports.

## Important Metadata
- Path: `sources/base-system/btrfs-progs/tests/fsck-tests/065-valid-log-tree/hole.img.xz`
- Container type: XZ compressed data (CRC64)
- Size (compressed): 1292 bytes
- Size (uncompressed): 185344 bytes (181.0 KiB)
- SHA-256: `2419d4858907d5448ff7dbe2f786987b5db581ede91bc6448fc89109f262dac1`
- Integrity check: `xz -t` passes
- Content signal: decompressed stream contains Btrfs superblock magic marker `_BHRfS_M`

## Dependencies
- Collected automatically by `check_all_images` in `test.sh`.
- Depends on test framework extraction/restore logic in `sources/base-system/btrfs-progs/tests/common`.
- Checked via `btrfs check` through `run_check` failure-handling wrapper.

## Integration Role
Provides sparse/hole-oriented valid-image coverage inside the `065-valid-log-tree` regression test. It helps ensure checker logic distinguishes valid holes from corruption patterns.

## Risks
- Behavior intent is encoded by fixture name, not explicit metadata.
- Binary fixtures are difficult to review manually; accidental byte-level changes are high risk.
- Test pass/fail can depend on specific `btrfs-progs` checker implementation details.

## Study Notes
- Use alongside sibling fixture outputs to characterize hole-handling regression boundaries.
- If reproducing manually, preserve exact decompressed size and superblock signature when rebuilding fixtures.
