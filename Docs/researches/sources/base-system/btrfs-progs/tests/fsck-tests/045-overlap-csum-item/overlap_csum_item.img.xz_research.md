# Research: sources/base-system/btrfs-progs/tests/fsck-tests/045-overlap-csum-item/overlap_csum_item.img.xz

## Purpose
Binary test fixture used by btrfs-progs fsck tests to validate detection of overlapping checksum (csum) items. It is consumed indirectly by the test harness via `check_all_images` in the sibling `test.sh`.

## File Metadata / Provenance
- Path: `sources/base-system/btrfs-progs/tests/fsck-tests/045-overlap-csum-item/overlap_csum_item.img.xz`
- Size: 2172 bytes (compressed)
- Type: XZ compressed data (`CRC64` check)
- Permissions: `-rw-r--r--`
- Modified time: `May 22 12:21:01 2026`
- Container structure: 1 stream, 1 block
- Uncompressed size: 4096 bytes
- SHA-256 (compressed): `0a813874facfc650a6359d6203acf069a4fbfe08d0ff733cfd2119e4f75981fe`
- SHA-256 (decompressed payload): `f0de645c0264a9f1a621eb93945ed7892cda7edcc76bfa1c8a46a8b8b727c980`
- Magic bytes: `fd377a585a00` (XZ signature)

## Important Data Characteristics
- Small, deterministic image-sized payload (4 KiB uncompressed), suitable for fast negative-path fsck validation.
- Named for the defect class (`overlap_csum_item`), indicating crafted on-disk metadata corruption pattern.

## Dependencies
- Runtime dependency on decompression support in the test framework/tooling.
- Functional dependency on `btrfs check` behavior and expected error reporting.

## Integration Role
- Acts as the primary input artifact for test case `045-overlap-csum-item`.
- Loaded through shared fsck test infrastructure, not directly by bespoke script logic.

## Risks
- If image bytes drift, expected failure mode/message may change and silently invalidate regression intent.
- Compression/container changes (still same payload) can affect reproducibility checks if tooling verifies exact binary hash.
- Opaque binary: corruption semantics are not self-documenting without external generation history.

## Study Notes
- For deep debugging, pair this fixture with the exact `btrfs check` stderr output captured during test runs.
- Consider documenting fixture-generation steps elsewhere to preserve provenance beyond file naming.
