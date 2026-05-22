# Research: sources/base-system/btrfs-progs/check/mode-common.h

## Purpose
Declares shared checker state, inline helpers, and repair/check APIs used by both low-memory and original check modes.

## Important Symbols/Config
- `struct node_refs`: per-level tracking for shared-node traversal decisions (`bytenr`, `refs`, `need_check`, `checked`, `full_backref`).
- `enum task_position` and `struct task_ctx`: progress/task phase tracking.
- Global accounting/state exports: `bytes_used`, `total_csum_bytes`, `total_btree_bytes`, `duplicate_extents`, `delete_items`, `no_holes`, `check_data_csum`, etc.
- `imode_to_type()`, `is_valid_imode()`, `fs_root_objectid()`: core inline semantics used repeatedly in inode/root checks.
- Shared repair/check APIs: mode repair, csum rebuild, device/super fixes, orphan recovery.

## Dependencies
- POSIX mode bits (`sys/stat.h`) plus Btrfs UAPI/ctree definitions.
- Messaging and transaction/tree structures referenced from other checker modules.

## Integration Role
Defines the common interface boundary so mode-specific implementations can reuse identical repair semantics for inode modes, checksums, and metadata accounting.

## Risks
- Many global externs imply high cross-module coupling and side effects.
- Strict mode validation can trigger write repairs; callers must handle readonly vs repair mode correctly.
- Alignment check helper warns only; issues may still affect future subpage environments.

## Study Notes
Use this header as the map of “shared services” before reading `mode-common.c` and `mode-lowmem.c`.
