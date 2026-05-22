# Research: sources/base-system/btrfs-progs/convert/common.h

## Purpose
Shared convert-layer API contract for creating initial btrfs structures and file extents during conversion.

## Important Symbols / Config
- `struct btrfs_convert_context`: central runtime state (source fs stats, UUID/label, chosen converter ops, and cache trees for used/data/free spaces).
- `SOURCE_FS_UUID_SIZE`: fixed UUID byte length (`16`).
- `struct simple_range`, `range_end()`: lightweight range utility used for reserved-area checks.
- `make_convert_btrfs(...)`: initializes temporary btrfs on device.
- `btrfs_convert_file_extent(...)`: inserts converted file extents into btrfs metadata/extent trees.

## Dependencies
- Btrfs kernel-shared structures (`btrfs_tree.h`), extent cache API.
- Forward linkage to mkfs config (`struct btrfs_mkfs_config`).

## Integration Role
Defines the data model passed across `main.c`, `common.c`, and source-specific backends (`ext2`/`reiserfs`) during conversion.

## Risks
- Context fields are heavily stateful; misuse or missed initialization/cleanup of cache trees can leak memory or corrupt placement logic.

## Study Notes
- `free_space_initial` is a snapshot for ENOSPC diagnostics; later mutation of `free_space` is expected.
