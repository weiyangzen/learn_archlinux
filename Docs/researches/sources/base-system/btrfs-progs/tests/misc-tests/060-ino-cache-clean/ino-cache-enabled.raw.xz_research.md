# Research: sources/base-system/btrfs-progs/tests/misc-tests/060-ino-cache-clean/ino-cache-enabled.raw.xz

## Purpose
This file is a compressed Btrfs test image fixture used by the `060-ino-cache-clean` misc test. It provides a prebuilt filesystem state where inode cache data exists and can be removed/validated by the test script.

## File Metadata and Provenance
- Path: `sources/base-system/btrfs-progs/tests/misc-tests/060-ino-cache-clean/ino-cache-enabled.raw.xz`
- Size: `160420` bytes
- Type: `XZ compressed data, checksum CRC64`
- `xz -l` summary:
  - Streams: `1`
  - Blocks: `6`
  - Compressed: `156.7 KiB`
  - Uncompressed: `1024.0 MiB`
  - Checksum: `CRC64`

## Important Config/Content Characteristics
- Binary artifact (not human-readable in repository form).
- Encapsulates a large (`1 GiB`) raw disk image in compact form for deterministic test setup.
- Named to indicate inode cache enabled state: `ino-cache-enabled`.

## Dependencies
- Consumed by `test.sh` via `extract_image "./ino-cache-enabled.raw.xz"` from the btrfs test harness (`$TEST_TOP/common`).
- Requires an `xz`-capable extraction path in the test framework.
- Downstream operations rely on `btrfs` utility commands against the extracted raw image.

## Integration Role
- Serves as canonical fixture for validating `btrfs rescue clear-ino-cache` behavior.
- Ensures test reproducibility by avoiding runtime image synthesis.
- Coupled to expected tree IDs and metadata layout that `test.sh` inspects (`fs`, `256`, `257`, `csum`).

## Risks
- Fixture drift risk: if `btrfs` metadata format/output changes, this static image may no longer exercise intended code paths or may fail assertions.
- Size/performance risk: uncompressed image is large (1 GiB), so extraction/storage overhead can impact CI runtime or disk quotas.
- Opaque-state risk: because content is binary, subtle corruption may be hard to diagnose without regeneration tooling and known-good checksums.

## Study Notes
- Treat this as a golden input dataset for one specific regression-style test.
- For maintenance, keep script assertions synchronized with the fixture’s internal tree topology.
- If failures appear after upstream format/tooling changes, regenerate fixture and re-baseline expected dump-tree patterns.
