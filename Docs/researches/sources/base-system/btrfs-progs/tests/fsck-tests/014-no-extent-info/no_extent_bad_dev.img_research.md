# Research: sources/base-system/btrfs-progs/tests/fsck-tests/014-no-extent-info/no_extent_bad_dev.img

## Purpose
Binary metadata-dump style test artifact paired with case `014-no-extent-info`, likely representing a damaged-device variant for fsck behavior coverage.

## Important symbols/config
- File type: generic `data` (not directly recognized by `file` as raw filesystem).
- Size: `4096` bytes.
- `sha256`: `8abc252ad237dd880d8a6966f8cc1072b8aaf8dddf278ee2ef61b338c3ab7a7a`.
- First 256 bytes show structured non-random header-like values (not plaintext), then large zero padding.

## Dependencies
- `check_all_images()` discovers `*.img` and passes to `extract_image()`.
- For `.img`, extractor attempts `btrfs-image -r <image> <image>.restored` unless `.restored` already exists.
- Requires `btrfs-image` tool availability (validated by `fsck-tests.sh` prerequisite checks).

## Integration role
- Participates as a type-1 fsck image input in the same directory as `no_extent.raw.xz`.
- Expands scenario coverage by testing restore/check behavior on a compact `.img` artifact path, not only raw `.raw.xz` input.

## Risks
- If `btrfs-image -r` behavior changes across versions, this tiny `.img` may become fragile and fail before intended fsck assertions.
- Because format is opaque at text level, accidental corruption is hard to detect without checksum validation.
- Coexistence with another image in same case means failures may be order-sensitive when debugging aggregated logs.

## Study notes
- Treat this file as curated binary fixture; practical provenance signals are path naming, harness conventions, and checksum.
- At only 4 KiB, it appears purpose-built to trigger a narrow recovery path rather than represent a full realistic dump.
