# Research: sources/base-system/btrfs-progs/tests/fsck-tests/058-bad-free-space-tree-entry/corrupt-free-space-tree.img.xz

## Purpose
Prebuilt corrupted Btrfs metadata image fixture used by `btrfs-progs` fsck test case `058-bad-free-space-tree-entry`. It is intended to make `btrfs check` detect and repair a bad free-space-tree entry through the generic fsck image pipeline.

## Metadata / Provenance
- Source path: `sources/base-system/btrfs-progs/tests/fsck-tests/058-bad-free-space-tree-entry/corrupt-free-space-tree.img.xz`
- File kind: XZ-compressed binary blob (`CRC64` check)
- On-disk size: `1368` bytes
- XZ listed uncompressed size: `149.0 KiB` (`152576` bytes)
- Local mtime observed: `May 22 12:21:01 2026`
- Decompressed `file(1)` result: generic `data` (not self-describing container)
- First bytes of decompressed payload begin with non-text binary header (`8b 66 95 72 e2 25 5c bd ...`), then mostly zeroed region in first 256 bytes.

## Important Symbols / Config
No code symbols inside the blob. Operationally tied to test harness conventions:
- Extension-driven extraction in `tests/common` `extract_image()` handles `*.img.xz`.
- Generic corruption/repair flow in `tests/common` `check_image()` runs:
1. `btrfs check` expecting failure on corruption.
2. `btrfs check --repair --force`.
3. final `btrfs check` expecting clean state.
- `tests/fsck-tests.sh` treats directories without `test.sh` as type-1 image fixtures and calls `check_all_images`.

## Dependencies
Runtime dependencies are indirect via harness:
- `xz` for decompression.
- `btrfs-image -r` to restore `*.img` into `*.restored` filesystem image.
- `btrfs check` from built `btrfs-progs`.
- fsck framework scripts: `tests/common`, `tests/fsck-tests.sh`.

## Integration Role
This file is one of two fixtures in `058-bad-free-space-tree-entry/` and is auto-discovered by `find ... -iname '*.img.xz'` in `check_all_images()`. It provides a reproducible corruption sample focused on free-space-tree entry validation in fsck regression coverage.

## Risks
- Opaque binary fixture: semantic intent is inferred from path/name and harness behavior, not embedded metadata.
- Small compressed artifact can silently become stale relative to newer kernel/progs behavior.
- If restoration/parsing expectations in `btrfs-image` change, this fixture may fail for tooling reasons instead of target regression.

## Study Notes
- This case has no local `test.sh`; behavior is entirely generic harness execution.
- Nearby `037-freespacetree-repair/test.sh` documents related free-space-tree corruption scenarios (bitmap/extent), giving confidence this fixture family targets FST validation/repair paths.
- For deeper reverse engineering, open decompressed restored image with `btrfs inspect-internal` and compare key/item anomalies against healthy baseline.
