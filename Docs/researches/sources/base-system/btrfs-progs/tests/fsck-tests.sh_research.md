# Research: sources/base-system/btrfs-progs/tests/fsck-tests.sh

## Purpose
Runner for fsck-focused regression tests over crafted images and custom scripts under `fsck-tests/*`.

## Important symbols/config
- Preconditions: `btrfs-corrupt-block`, `btrfs-image`, `btrfs`, `btrfstune`, kernel support.
- Two case modes:
- Type 1: image-only directories processed by `check_all_images`.
- Type 2: custom executable `test.sh`.
- Supports `TEST` and `TEST_FROM` selective/resume behavior.

## Dependencies
- Shared helpers from `common` (image extraction/check logic).
- Internal test binaries and writable test workspace.

## Integration role
Primary driver for repair/checker regressions and corruption-handling behavior.

## Risks
- Extensive image operations are slow and storage-heavy.
- Failure path stops suite early by design, so later regressions may be masked until prior failures are fixed.

## Study notes
- Comments document intentional handling of subpage-warning checks for some overridden tests.
