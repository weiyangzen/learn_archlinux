# Research: sources/base-system/btrfs-progs/tests/fsck-tests/058-bad-free-space-tree-entry/corrupt-free-space-tree2.img.xz

## Purpose
Second prebuilt corrupted Btrfs metadata image fixture for fsck test case `058-bad-free-space-tree-entry`. It broadens coverage by supplying a different free-space-tree corruption layout from `corrupt-free-space-tree.img.xz`.

## Metadata / Provenance
- Source path: `sources/base-system/btrfs-progs/tests/fsck-tests/058-bad-free-space-tree-entry/corrupt-free-space-tree2.img.xz`
- File kind: XZ-compressed binary blob (`CRC64` check)
- On-disk size: `1244` bytes
- XZ listed uncompressed size: `149.0 KiB` (`152576` bytes)
- Local mtime observed: `May 22 12:21:01 2026`
- Decompressed `file(1)` result: generic `data`
- First bytes differ from sibling fixture (notably early qword/fields), indicating intentionally distinct corruption encoding despite equal uncompressed size.

## Important Symbols / Config
No readable symbols inside binary. Test harness coupling:
- `extract_image()` in `tests/common` handles `.img.xz` decompression and restoration.
- `check_image()` in `tests/common` enforces detect -> repair -> verify cycle using `btrfs check`.
- `tests/fsck-tests.sh` executes directories without `test.sh` as image-only test sets.

## Dependencies
Indirect dependencies through fsck harness:
- `xz` decompression toolchain.
- `btrfs-image` for restore phase.
- `btrfs check` for corruption detection/repair assertions.
- Shared test framework scripts and result logging.

## Integration Role
Acts as a companion fixture in the same case directory. Both images are enumerated and processed serially by `check_all_images()`, increasing regression confidence for multiple malformed free-space-tree entry patterns.

## Risks
- Binary-only artifact has low inspectability; accidental changes are hard to review semantically.
- Reliance on extension-based handling means rename/misplacement can silently remove it from test coverage.
- Equal decompressed size to sibling may hide materially different corruption details unless explicitly diffed at restored B-tree level.

## Study Notes
- Directory-level naming (`058-bad-free-space-tree-entry`) is the primary intent signal.
- Header bytes diverge from `corrupt-free-space-tree.img.xz`, supporting assumption that this is a second independent malformed case, not duplicate compression.
- Recommended deeper study: restore both and compare `btrfs inspect-internal dump-tree -t free-space` output to map exact key/type damage.
