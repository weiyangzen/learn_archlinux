# Research: sources/base-system/btrfs-progs/tests/misc-tests/025-zstd-compression/compress.raw.xz

## Purpose
`compress.raw.xz` is a packaged fixture image for `btrfs-progs` misc test `025-zstd-compression`. It provides a prebuilt Btrfs filesystem state used to validate zstd compatibility and mixed-compression metadata handling without rebuilding the fixture during test execution.

## Important Metadata / Config
- Path: `sources/base-system/btrfs-progs/tests/misc-tests/025-zstd-compression/compress.raw.xz`
- Size (compressed): `18,220` bytes
- Type: `XZ compressed data, checksum CRC64`
- Stream info (`xz -l`):
  - Streams: `1`
  - Blocks: `1`
  - Compressed: `17.8 KiB`
  - Uncompressed: `100.0 MiB`
  - Ratio: `0.000`
  - Integrity check: `CRC64`
- Header signature (first bytes): `fd 37 7a 58 5a 00` (valid XZ magic)
- File mode: `-rw-r--r--`

## Dependencies
- Consumed by test harness helper `extract_image` in sibling `test.sh`.
- Requires tooling support in the test environment for XZ extraction (indirectly via test common helpers).
- Downstream validation depends on `btrfs` userspace tool behaviors against the extracted raw image.

## Integration Role
- Serves as the canonical input artifact for the zstd compression compatibility scenario.
- Encodes expected filesystem properties later asserted by the test:
  - extents compressed with zlib/lzo/zstd
  - superblock incompat flag `COMPRESS_ZSTD`
  - restorable file payloads that match expected content digests

## Risks
- Fixture brittleness: any corruption or accidental re-generation can invalidate assertions while leaving script logic unchanged.
- Hidden provenance risk: binary fixture content origin/history is not self-describing in-file; trust is delegated to repo history and test reviews.
- Toolchain drift: future changes in extract/restore behavior may expose latent fixture assumptions.

## Study Notes
- This is intentionally binary and not line-readable; analysis is based on filesystem metadata, compression container properties, and the consuming test script.
- The very high compression ratio is consistent with a sparse/zero-heavy 100 MiB raw image used for deterministic compression feature validation.

