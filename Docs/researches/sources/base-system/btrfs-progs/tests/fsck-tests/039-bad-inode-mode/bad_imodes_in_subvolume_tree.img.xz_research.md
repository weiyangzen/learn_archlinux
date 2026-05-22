# Research: sources/base-system/btrfs-progs/tests/fsck-tests/039-bad-inode-mode/bad_imodes_in_subvolume_tree.img.xz

## Purpose
Compressed Btrfs metadata-dump style fixture (by `.img.xz` convention) for inode-mode corruption in subvolume tree structures (per filename). Used by generic fsck image pipeline in test `039-bad-inode-mode`.

## Important Symbols / Config
- Artifact name: `bad_imodes_in_subvolume_tree.img.xz`
- Harness interpretation (from `tests/common:extract_image`):
  - `.img.xz` decompresses to `.img`
  - `btrfs-image -r` restores `.img` into `.img.restored`
  - restored image then goes through `check_image` (`detect failure -> repair -> recheck`).
- Directory has no `test.sh`, so this file is consumed by `check_all_images()` automatically.

## Dependencies
- Runtime tools: `xz`, `btrfs-image`, `btrfs`
- `sources/base-system/btrfs-progs/tests/common` extract/restore/check functions
- `sources/base-system/btrfs-progs/tests/fsck-tests.sh` auto-discovery and Type-1 execution model
- Sibling `.lowmem_repairable` for lowmem repair permissiveness

## Integration Role
Second fixture in the same test directory, complementing the raw image variant. It exercises the metadata-dump restore path (`btrfs-image -r`) before fsck verification and repair.

## Risks
- Binary payload is opaque without domain-specific parsers; corruption target details are not self-describing.
- Very small restored input (4 KiB pre-restore container) makes intent easy to misread unless harness behavior is known.
- If `btrfs-image` restore format evolves, fixture compatibility may break earlier than raw-image fixtures.

## Study Notes (Binary Metadata / Provenance)
- On-disk size: 2,956 bytes
- File type: `XZ compressed data, checksum CRC64`
- XZ uncompressed size: 4,096 bytes
- Decompressed probe via `file` reports generic `data` (not directly mountable/raw-FS recognizable)
- Hex inspection shows structured header-like bytes plus compressed blocks beginning at offset `0x400`, consistent with containerized metadata payload
- SHA-256: `aefa445ef1a507963a00f4b68a452c7eee85c343901e15c436dcc7a93d0c71c9`
