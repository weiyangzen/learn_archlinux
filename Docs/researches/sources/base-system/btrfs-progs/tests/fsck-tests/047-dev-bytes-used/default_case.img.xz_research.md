# Research: `sources/base-system/btrfs-progs/tests/fsck-tests/047-dev-bytes-used/default_case.img.xz`

## Purpose
This is a compressed crafted filesystem image used as test input for fsck test case `047-dev-bytes-used`. It provides a reproducible corruption/layout state for checker validation and repair behavior.

## Important symbols/config
- Filename: `default_case.img.xz`
- Compression/container: `XZ` with `CRC64` check.
- Measured metadata (local):
  - Compressed size: `1896` bytes
  - Uncompressed size: `3072` bytes
  - Streams/blocks: `1/1`

## Dependencies
- Consumed by fsck test harness (`sources/base-system/btrfs-progs/tests/fsck-tests.sh`) through generic image checking flow for directories without `test.sh`.
- Paired with `.lowmem_repairable` in the same directory for lowmem repair eligibility when override mode is enabled.
- Requires btrfs test runtime tools noted by harness (`btrfs`, `btrfs-image`, `btrfs-corrupt-block`, `btrfstune`) and common helper scripts.

## Integration role
Acts as canonical fixture data for the `047-dev-bytes-used` regression scenario. The harness iterates test directories, detects this image artifact, and runs standard check/repair verification paths. Its colocated lowmem beacon signals that lowmem repair execution is allowed for this fixture.

## Risks
- Binary fixture opacity: semantic intent is not self-describing without historical bug context or external notes.
- Compression/container corruption or line-ending conversion mishandling during transfers can invalidate the test case.
- Small fixture size may limit scenario breadth; if checker behavior changes, this sample may stop representing real-world edge patterns.

## Study notes
- File type detection: `XZ compressed data, checksum CRC64`.
- No adjacent `test.sh` exists in this case directory, so this file is expected to run under the generic fsck image workflow.
- Provenance context in tree: many fsck cases use similar prebuilt `.img/.img.xz/.raw.xz` artifacts; this file follows that established pattern.
