# Research: sources/base-system/btrfs-progs/tests/fsck-tests/042-half-dropped-inode/default.raw.xz

## Purpose
This file is a compressed filesystem test image used by the btrfs-progs fsck test case `042-half-dropped-inode`. It provides a deterministic on-disk state that reproduces a "half-dropped inode" scenario for `btrfs check` validation.

## Metadata and Provenance
- Path: `sources/base-system/btrfs-progs/tests/fsck-tests/042-half-dropped-inode/default.raw.xz`
- Size: `58,940` bytes
- File type: `XZ compressed data, checksum CRC64`
- SHA-256: `ed89e3411c052d2d490eb361484d81bbb2e1c44e2effec852cdd38c3671a4fea`
- Container stats (`xz -l`):
  - Streams: `1`
  - Compressed size: `57.6 KiB`
  - Uncompressed size: `256.0 MiB`
  - Ratio: `0.000` (highly sparse/compressible raw image)

## Important Data Characteristics
- Artifact format indicates a raw disk image compressed for repository storage efficiency.
- Uncompressed size (`256 MiB`) suggests a full block-device-like test image rather than a tiny fixture blob.
- The test folder context (`fsck-tests/042-half-dropped-inode`) implies this image encodes specific inode/item tree inconsistencies expected by the checker.

## Dependencies
- Consumed by the fsck test harness functions from `tests/common` (via the local `test.sh` script), especially image discovery and check execution (`check_all_images`, `run_check`).
- Requires `btrfs` userspace tooling available in test environment.
- Requires decompression support for `.xz` fixtures in the surrounding test framework.

## Integration Role
- Acts as primary input fixture for automated regression testing.
- Enables repeatable validation that `btrfs check` handles orphan/half-dropped inode accounting without false positives.
- Provides a reproducible state that would be difficult and expensive to regenerate dynamically during each test run.

## Risks
- Binary fixture is opaque; accidental corruption can silently alter expected test behavior.
- Fixture provenance depends on historical kernel + dm-log-writes reproduction process documented in `test.sh`, which is nontrivial to recreate.
- If checker output format/semantics evolve, fixture may remain valid but assertions in higher-level harness could drift.

## Study Notes
- Keep this fixture immutable unless intentionally refreshing regression coverage.
- If refresh is needed, preserve and compare SHA-256 plus check output deltas to avoid unintentional behavior changes.
- Pair analysis with `test.sh` comments, which document the original scenario capture method.
