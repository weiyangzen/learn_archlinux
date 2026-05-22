# Research: sources/base-system/btrfs-progs/tests/fsck-tests/049-dir-hard-link/default.img.xz

## Purpose
`default.img.xz` is the compressed test fixture image used by fsck test `049-dir-hard-link`. It likely contains a deliberately corrupted Btrfs filesystem state where a directory has an invalid hard-link count scenario ("dir with 2 links").

## File Metadata / Provenance
- Path: `sources/base-system/btrfs-progs/tests/fsck-tests/049-dir-hard-link/default.img.xz`
- Size: `1712` bytes (compressed)
- Type: `XZ compressed data, checksum CRC64`
- XZ stream details:
  - Streams: `1`
  - Blocks: `1`
  - Uncompressed size: `3072` bytes
  - Compression ratio: `0.557`
  - Integrity check: `CRC64`

## Important Symbols / Config
- No in-file symbols (binary fixture).
- Naming convention `default.img.xz` indicates this is the default image consumed by the fsck-test harness via shared `check_all_images` logic.

## Dependencies
- Requires `xz` decompression support in the test harness/tooling.
- Consumed by Btrfs fsck test infrastructure (`test.sh` plus shared `common` helpers).
- Runtime dependency on `btrfs check` behavior for corrupted image validation.

## Integration Role
- Acts as the data input for regression coverage: ensures `btrfs check` fails on this crafted corruption case.
- Coupled with `test.sh` assertions that failure is mandatory; this image defines the concrete corruption pattern being tested.

## Risks
- Fixture opacity: corruption specifics are not self-describing without unpacking and deeper filesystem inspection.
- Small fixture size (`3 KiB` uncompressed) suggests a minimal crafted image; accidental regeneration could remove the targeted corruption.
- If filesystem checker behavior changes, this fixture may become stale and either falsely pass or fail for the wrong reason.

## Study Notes
- For deeper auditing, decompress and inspect with low-level Btrfs tools to verify exact metadata inconsistency.
- Keep fixture and assertion message aligned with upstream bug description (directory with 2 links).
