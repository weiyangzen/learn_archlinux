# Folder Research: sources/base-system/btrfs-progs/check

This folder-level research note was generated from completed per-file research artifacts.

## Coverage

- Direct files: 11
- Recursive files: 11
- Direct child folders: 0

## Direct Child Folders

- None

## Direct File Signals

### `sources/base-system/btrfs-progs/check/common.h`

- Status: `OK`
- Defines shared in-memory record types and helper APIs used by Btrfs checkers to reconcile chunk, block-group, and device-extent metadata from on-disk trees.
- - `struct block_group_record`, `struct chunk_record`, `struct device_extent_record`: normalized records for on-disk items.

### `sources/base-system/btrfs-progs/check/main.c`

- Status: `OK`
- This per-file research document was synthesized from completed oversized-file chunk reports.
- Source path: `sources/base-system/btrfs-progs/check/main.c`

### `sources/base-system/btrfs-progs/check/mode-common.c`

- Status: `OK`
- Implements shared logic for checker modes: inode/link repair helpers, child-node validation, mode detection/reset, csum-tree reconstruction, extent-generation probing, and super/device consistency repair.
- - Global task state: `struct task_ctx g_task_ctx`.

### `sources/base-system/btrfs-progs/check/mode-common.h`

- Status: `OK`
- Declares shared checker state, inline helpers, and repair/check APIs used by both low-memory and original check modes.
- - `struct node_refs`: per-level tracking for shared-node traversal decisions (`bytenr`, `refs`, `need_check`, `checked`, `full_backref`).

### `sources/base-system/btrfs-progs/check/mode-lowmem.c`

- Status: `OK`
- Implements the low-memory Btrfs checker/repair workflow: tree walking, inode/dir/extent/backref validation, chunk-device-blockgroup reconciliation, and optional transactional repairs with path re-seek logic.
- - Global state: `last_allocated_chunk`, `total_used`, `found_free_ino_cache`.

### `sources/base-system/btrfs-progs/check/mode-lowmem.h`

- Status: `OK`
- Defines lowmem-mode error bitmap constants and declares the two lowmem check entrypoints.
- - Fs-tree/content error bits: `DIR_ITEM_*`, `INODE_*`, `FILE_EXTENT_ERROR`, `CSUM_ITEM_MISSING`, `LINK_COUNT_ERROR`, `UNKNOWN_KEY`, `SUPER_BYTES_USED_ERROR`, etc.

### `sources/base-system/btrfs-progs/check/mode-original.h`

- Status: `OK`
- Defines data structures and error namespaces for the original (non-lowmem) checker mode, which builds richer in-memory graphs for backref and inode/root consistency analysis.
- - Backref model:

### `sources/base-system/btrfs-progs/check/qgroup-verify.c`

- Status: `OK`
- Implements offline qgroup verification and targeted qgroup repair for `btrfs check`/`mkfs` flows. It reconstructs extent ownership from extent/backref metadata, recomputes referenced and exclusive byte counters per qg...
- - Global state:

### `sources/base-system/btrfs-progs/check/qgroup-verify.h`

- Status: `OK`
- Public interface for qgroup verification/reporting/repair logic used by `btrfs check` and related tooling.
- - `int qgroup_verify_all(struct btrfs_fs_info *info)`: run full qgroup verification.

### `sources/base-system/btrfs-progs/check/repair.c`

- Status: `OK`
- Implements shared repair/check helpers for tree-key fixups, corrupt extent recording, used-block discovery, block-group accounting rebuild, orphan device-extent removal, and per-block structural validation hooks.
- - `int opt_check_repair`: global mode flag (declared extern in header) influencing broader check behavior.

### `sources/base-system/btrfs-progs/check/repair.h`

- Status: `OK`
- Declares repair-mode flags, corruption-record structure, and repair/mark/check helper APIs used across `btrfs-progs` check and related maintenance code.
- - `extern int opt_check_repair`: global repair-mode switch.


## Integration Notes

- Folder role is inferred from source-tree position, child folders, and direct per-file research notes.
- Use child folder reports for deeper subsystem detail when this folder has many descendants.
- Risk and test signals are inherited from direct file research notes and should be checked at file level for exact evidence.
