# Research: sources/base-system/btrfs-progs/libbtrfs/ctree.h

## Purpose
Primary libbtrfs core header describing on-disk and in-memory Btrfs structures, key/object/type constants, feature flags, and a large accessor macro/function layer for endian-safe field manipulation.

## Important Symbols / Config
- Filesystem identity/layout constants:
- `BTRFS_MAGIC`, `BTRFS_MAGIC_TEMPORARY`, `BTRFS_*_TREE_OBJECTID`, `BTRFS_FIRST_FREE_OBJECTID`.
- On-disk structure definitions:
- `struct btrfs_super_block`, `btrfs_header`, `btrfs_root_item`, `btrfs_inode_item`, `btrfs_file_extent_item`, `btrfs_chunk`, `btrfs_dev_item`, many others.
- Feature compatibility gates:
- `BTRFS_FEATURE_COMPAT_*`, `BTRFS_FEATURE_COMPAT_RO_*`, `BTRFS_FEATURE_INCOMPAT_*`, and `*_SUPP` masks.
- Item/key namespaces:
- `BTRFS_*_KEY` definitions for inode/dir/extent/root/qgroup/free-space/etc item types.
- Accessor generation macros:
- `BTRFS_SETGET_FUNCS`, `BTRFS_SETGET_STACK_FUNCS`, `BTRFS_SETGET_HEADER_FUNCS` generate LE-safe readers/writers.
- Core helper APIs:
- key conversion (`btrfs_disk_key_to_cpu`, `btrfs_cpu_key_to_disk`), leaf/item pointer helpers, insert/delete prototypes.

## Dependencies
- Includes `kerncompat.h`, `rbtree_types.h`, and `ioctl.h` (flat or installed include mode).
- Uses kernel-style integer types (`u64`, `__le64`, etc.) and container/rbtree style definitions.

## Integration Role
Acts as the contract layer for almost all libbtrfs code. Send/UUID/ioctl utilities rely on these struct layouts and accessor helpers to parse/search metadata safely and consistently.

## Risks
- ABI/layout sensitivity is extreme: packed structs and explicit offsets must stay synchronized with kernel UAPI and on-disk format.
- Large macro surface can obscure control flow and complicate debugging/type errors.
- Duplicate naming compatibility aliases exist (e.g., `BTRFS_BALANCE_ITEM_KEY` historical aliasing), which can confuse maintenance.
- Changes to supported feature masks directly affect mount/read compatibility behavior.

## Study Notes
- Treat file as layered reference:
1. global constants and tree/object IDs,
2. core structs,
3. feature/key flags,
4. accessor macro expansion region,
5. small inline helpers and final prototypes.
- When analyzing metadata parsers, always map to the relevant `BTRFS_SETGET_*` helper instead of raw field dereference.
