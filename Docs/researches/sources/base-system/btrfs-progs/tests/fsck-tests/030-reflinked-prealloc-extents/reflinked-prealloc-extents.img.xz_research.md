# Research: sources/base-system/btrfs-progs/tests/fsck-tests/030-reflinked-prealloc-extents/reflinked-prealloc-extents.img.xz

## File Identity
- Path: `sources/base-system/btrfs-progs/tests/fsck-tests/030-reflinked-prealloc-extents/reflinked-prealloc-extents.img.xz`
- Type: XZ compressed data (CRC64 checksum)
- Size: 3244 bytes (compressed)
- Container metadata (`xz --list`): 1 stream, 1 block, uncompressed size 421.0 KiB, ratio 0.008

## Purpose
- Provides a prebuilt filesystem image fixture used by the fsck test case `030-reflinked-prealloc-extents`.
- Encodes a crafted Btrfs on-disk state that is hard to reproduce deterministically during every test run.

## Important Symbols / Config
- No source symbols (binary test artifact).
- Naming convention ties it directly to the scenario under test: `reflinked-prealloc-extents`.
- Compression format and integrity check: XZ + CRC64.

## Dependencies
- Consumed indirectly by the test harness in `test.sh` through `check_all_images` from the shared test framework (`$TEST_TOP/common`).
- Requires `btrfs check` tooling at execution time via the wrapper function in `test.sh`.

## Integration Role
- Acts as the canonical input image for regression detection in `btrfs check` behavior.
- Ensures the checker is evaluated against a specific reflink/prealloc edge case without runtime image construction variability.

## Risks
- Binary fixture opacity: difficult to inspect intent without companion documentation/comments.
- Tooling drift risk: future `btrfs check` behavior changes may require regenerating fixture or expectations.
- Provenance risk: if fixture is replaced without recorded generation steps, reproducibility and trust decrease.

## Study Notes
- Neighbor script comments document the scenario: shared extent referenced as prealloc in one inode and regular extent in another after reflink/write sequence.
- The small compressed size and 421 KiB expanded size indicate a compact targeted image, likely minimal repro data only.
- For deeper validation, pair this artifact with `btrfs check` output capture in CI and keep generation recipe alongside fixture history.
