# Folder Research: sources/base-system/btrfs-progs/kernel-shared

This folder-level research note was generated from completed per-file research artifacts.

## Coverage

- Direct files: 51
- Recursive files: 53
- Direct child folders: 1

## Direct Child Folders

- `sources/base-system/btrfs-progs/kernel-shared/uapi`

## Direct File Signals

### `sources/base-system/btrfs-progs/kernel-shared/README.md`

- Status: `OK`
- This file is a synchronization ledger for `kernel-shared/` code in btrfs-progs, tracking which files are fully synced from kernel, partially synced, local-modified, TODO, or not needed.
- - No code symbols; content is status bullets.

### `sources/base-system/btrfs-progs/kernel-shared/accessors.c`

- Status: `OK`
- Implements low-level, endian-safe field access helpers for extent-buffer-backed on-disk Btrfs structures.
- - `check_setget_bounds(...)`: validates offset+size against `eb->len`; warns on overflow and protects all generated getters/setters.

### `sources/base-system/btrfs-progs/kernel-shared/accessors.h`

- Status: `OK`
- Central inline accessor layer for Btrfs on-disk structs, generating typed field getters/setters for extent-buffer-backed and stack-backed objects.
- - Core generation macros:

### `sources/base-system/btrfs-progs/kernel-shared/async-thread.c`

- Status: `OK`
- Implements Btrfs workqueue abstraction with optional ordered work completion and adaptive concurrency thresholding.
- - `struct btrfs_workqueue`: wraps kernel workqueue plus ordered list, pending counters, and threshold controls.

### `sources/base-system/btrfs-progs/kernel-shared/async-thread.h`

- Status: `OK`
- Declares the public API and work item structure for Btrfs async/ordered workqueue subsystem.
- - `struct btrfs_work`: function pointers (`func`, `ordered_func`, `ordered_free`), `normal_work`, `ordered_list`, `flags`, owning `wq`.

### `sources/base-system/btrfs-progs/kernel-shared/backref.c`

- Status: `OK`
- Implements extent backreference resolution: mapping extents/logical addresses to referencing leaves, roots, inodes, and reconstructable filesystem paths.
- - Core structures:

### `sources/base-system/btrfs-progs/kernel-shared/backref.h`

- Status: `OK`
- Declares APIs and small helper structs for backreference, inode-reference, and path reconstruction operations.
- - `struct inode_fs_paths`: ties working `btrfs_path`, `fs_root`, and output `btrfs_data_container`.

### `sources/base-system/btrfs-progs/kernel-shared/compression.h`

- Status: `OK`
- Declares compression/decompression interfaces, limits, and workspace management abstractions for Btrfs compressed I/O.
- - Size limits:

### `sources/base-system/btrfs-progs/kernel-shared/ctree.c`

- Status: `OK`
- Core B-tree engine for Btrfs metadata: path search, COW of tree blocks, node/leaf split-balance operations, insertion/deletion, and tree traversal helpers.
- - Path management: `btrfs_alloc_path`, `btrfs_release_path`, `btrfs_free_path`.

### `sources/base-system/btrfs-progs/kernel-shared/ctree.h`

- Status: `OK`
- Primary shared Btrfs metadata header defining filesystem/tree structures, key type constants, feature masks, and core API declarations.
- - Global constants/features:

### `sources/base-system/btrfs-progs/kernel-shared/delayed-ref.c`

- Status: `OK`
- Implements delayed reference infrastructure for extent backref updates, batching and merging ref operations in RB trees before commit-time processing.
- - Cache objects:

### `sources/base-system/btrfs-progs/kernel-shared/delayed-ref.h`

- Status: `OK`
- Defines the delayed reference subsystem data model for Btrfs metadata/data ref accounting. This header is the contract for how delayed refs are represented, queued, merged, locked, and released during transaction proc...
- - `enum btrfs_delayed_ref_action`: operation type (`ADD/DROP ref`, `ADD extent`, `UPDATE head`).

### `sources/base-system/btrfs-progs/kernel-shared/dir-item.c`

- Status: `OK`
- Implements Btrfs directory/xattr item insertion, lookup, match, and deletion logic inside B-tree leaves, including hash-collision overflow handling and validation for dir item payload layout.
- - Core insertion helper: `insert_with_overflow()`.

### `sources/base-system/btrfs-progs/kernel-shared/disk-io.c`

- Status: `OK`
- Implements core Btrfs disk and metadata tree I/O in userspace tools: tree block verification/checksum, root loading, filesystem open/close orchestration, superblock read/write/backup handling, global root management,...
- - Tree block validation path:

### `sources/base-system/btrfs-progs/kernel-shared/disk-io.h`

- Status: `OK`
- Declares Btrfs userspace disk/tree I/O lifecycle APIs: opening filesystem trees, reading/writing tree blocks and superblocks, root setup/lookup, checksum utilities, and teardown/cache cleanup.
- - Open flags: `enum btrfs_open_ctree_flags`.

### `sources/base-system/btrfs-progs/kernel-shared/extent-io-tree.c`

- Status: `OK`
- Implements the extent-state RB-tree engine: range insertion/splitting/merging, state-bit transitions, lock/wait mechanics, range queries, and accounting-aware mutations for Btrfs extent I/O state tracking.
- - Initialization and lifecycle:

### `sources/base-system/btrfs-progs/kernel-shared/extent-io-tree.h`

- Status: `OK`
- Defines the extent-state RB-tree abstraction used to track per-range state bits (dirty, locked, delalloc, uptodate, reservation/accounting flags, etc.) and declares APIs for setting/clearing/locking/querying those sta...
- - Extent state bits enum includes operational and control bits:

### `sources/base-system/btrfs-progs/kernel-shared/extent-tree.c`

- Status: `OK`
- Implements core extent-tree and block-group lifecycle logic for `btrfs-progs` userspace: block group discovery/caching, extent backref accounting, extent allocation/freeing, delayed-ref execution, and block-group-tree...
- - `struct pending_extent_op`: internal op descriptor for delayed extent updates.

### `sources/base-system/btrfs-progs/kernel-shared/extent_io.c`

- Status: `OK`
- Provides userspace extent-buffer memory/cache management plus logical-to-physical disk I/O helpers (including RAID56 recovery/write parity paths) and buffer dirty-state tracking.
- - Cache lifecycle: `extent_buffer_init_cache()`, `extent_buffer_free_cache()`, `trim_extent_buffer_cache()`.

### `sources/base-system/btrfs-progs/kernel-shared/extent_io.h`

- Status: `OK`
- Header defining `extent_buffer` representation, flag bits, bitmap helpers, and the public API for extent-buffer memory, dirty-state, and disk I/O operations.
- - Flags: `EXTENT_BUFFER_UPTODATE`, `EXTENT_BUFFER_DIRTY`, `EXTENT_BUFFER_BAD_TRANSID`, `EXTENT_BUFFER_DUMMY`.

### `sources/base-system/btrfs-progs/kernel-shared/file-item.c`

- Status: `OK`
- Implements file-extent item insertion helpers (regular/hole/inline) and checksum-tree mutation logic (lookup/insert/update/delete of csum items).
- - Hole extent insertion: `btrfs_insert_hole_extent()` with NO_HOLES handling.

### `sources/base-system/btrfs-progs/kernel-shared/file-item.h`

- Status: `OK`
- Declares file-extent and checksum helper interfaces and inline sizing utilities for inline extent payloads.
- - `BTRFS_FILE_EXTENT_INLINE_DATA_START` and inline-size helpers:

### `sources/base-system/btrfs-progs/kernel-shared/file.c`

- Status: `OK`
- Userspace file-extent utility layer: extent-range lookup, conservative hole punching, and logical file reads from extent items.
- - Extent coverage lookup: `btrfs_get_extent()` returns overlap/not-found with search-slot-compatible path positioning.

### `sources/base-system/btrfs-progs/kernel-shared/free-space-cache.c`

- Status: `OK`
- Implements legacy free-space-cache loading and in-memory free-space rbtree management for block groups, including bitmap decoding and cache cleanup/removal.
- - Core structures:

### `sources/base-system/btrfs-progs/kernel-shared/free-space-cache.h`

- Status: `OK`
- Declares in-memory free-space cache control structures and APIs used for loading, querying, and mutating block-group free-space cache state.
- - `struct btrfs_free_space`: rb-node keyed by offset, extent length, optional bitmap, list linkage.

### `sources/base-system/btrfs-progs/kernel-shared/free-space-tree.c`

- Status: `OK`
- Implements free-space-tree v2 metadata operations: create/load/populate/clear tree, add/remove free ranges, and automatic representation switching between extent items and bitmap items.
- - Root selection: `btrfs_free_space_root()` (global root aware for `EXTENT_TREE_V2`).

### `sources/base-system/btrfs-progs/kernel-shared/free-space-tree.h`

- Status: `OK`
- Declares free-space-tree constants and external interfaces for loading/creating/updating free-space metadata in tree form.
- - Bitmap constants:

### `sources/base-system/btrfs-progs/kernel-shared/inode-item.c`

- Status: `OK`
- Implements low-level inode item/ref/extref insertion, lookup, and deletion against btree items, including inline name matching and fallback to extended refs.
- - Name scan helpers:

### `sources/base-system/btrfs-progs/kernel-shared/inode.c`

- Status: `OK`
- Provides userspace inode-management operations built on raw btree edits: directory index allocation, link/unlink, orphan insertion, inode creation, mkdir, inode flag updates, and free objectid search.
- - Directory/index helpers: `btrfs_find_free_dir_index()`, `btrfs_check_dir_conflict()`.

### `sources/base-system/btrfs-progs/kernel-shared/locking.c`

- Status: `OK`
- Provides minimal userspace stubs for root-node lock/read-lock helpers expected by shared codepaths.
- - `btrfs_read_lock_root_node()`

### `sources/base-system/btrfs-progs/kernel-shared/locking.h`

- Status: `OK`
- Defines locking/lockdep-facing interfaces used by shared btrfs tree code, while `btrfs-progs` builds mostly no-op inline implementations for runtime locking behavior.
- - `enum btrfs_lock_nesting`: lockdep subclass model (`NORMAL`, `COW`, `LEFT/RIGHT`, split/new-root variants).

### `sources/base-system/btrfs-progs/kernel-shared/messages.c`

- Status: `OK`
- Implements btrfs shared logging/error helpers: error decoding, filesystem error reporting, ratelimited printk path, and panic-report formatting.
- - `btrfs_decode_error(int)`: maps key errno values to btrfs-readable strings.

### `sources/base-system/btrfs-progs/kernel-shared/messages.h`

- Status: `OK`
- Defines the shared btrfs logging/assertion/error-handling macro surface used across kernel-shared code.
- - Logging wrappers: `btrfs_crit/err/warn/info`, `*_rl`, `btrfs_debug` variants.

### `sources/base-system/btrfs-progs/kernel-shared/misc.h`

- Status: `OK`
- Small utility header for shared helpers: range checks, bit helpers, waitqueue wake wrappers, simple rb-tree bytenr indexing, and bitmap range tests.
- - Generic helpers: `in_range`, `ENUM_BIT`, `mult_perc`, `is_power_of_two_u64`, `has_single_bit_set`.

### `sources/base-system/btrfs-progs/kernel-shared/print-tree.c`

- Status: `OK`
- Implements full textual decoding/printing of btrfs metadata structures: leaves, nodes, item payloads, flags, chunk/dev data, checksums, and superblock/backup structures.
- - Core entry points: `btrfs_print_tree`, `__btrfs_print_leaf`, `btrfs_print_superblock`.

### `sources/base-system/btrfs-progs/kernel-shared/print-tree.h`

- Status: `OK`
- Declares tree/superblock introspection and pretty-print APIs used by debugging and inspection tools.
- - Print traversal mode flags:

### `sources/base-system/btrfs-progs/kernel-shared/root-tree.c`

- Status: `OK`
- Implements operations on root tree items/references: find latest root item, update/insert/delete root entries, and add root refs/backrefs.
- - Root item lifecycle:

### `sources/base-system/btrfs-progs/kernel-shared/send.h`

- Status: `OK`
- Defines Btrfs send-stream protocol constants, command/attribute enums, wire-format headers, and ioctl entry declaration.
- - Stream identity/version:

### `sources/base-system/btrfs-progs/kernel-shared/transaction.c`

- Status: `OK`
- Implements simplified userspace transaction engine for btrfs-progs: start, abort cleanup, commit orchestration, dirty buffer writeback, and root update integration.
- - Reservation strategy:

### `sources/base-system/btrfs-progs/kernel-shared/transaction.h`

- Status: `OK`
- Declares transaction state model, transaction/handle structures, flags, and transaction lifecycle APIs for kernel-shared userspace implementation.
- - State machine: `enum btrfs_trans_state` (`RUNNING` .. `COMPLETED`).

### `sources/base-system/btrfs-progs/kernel-shared/tree-checker.c`

- Status: `OK`
- Comprehensive metadata integrity checker for Btrfs leaf/node blocks and selected item payloads. Designed to catch corruption/fuzzed content early during tree block reads.
- - Error reporters with rich context:

### `sources/base-system/btrfs-progs/kernel-shared/tree-checker.h`

- Status: `OK`
- Declares tree block validation interfaces and parent-check context for leaf/node/chunk integrity verification.
- - `struct btrfs_tree_parent_check`:

### `sources/base-system/btrfs-progs/kernel-shared/tree-mod-log.h`

- Status: `OK`
- Provides tree modification log types/API stubs required by shared code, with userspace no-op implementations.
- - Sequence tracking type: `struct btrfs_seq_list`, `BTRFS_SEQ_LIST_INIT`, `BTRFS_SEQ_LAST`.

### `sources/base-system/btrfs-progs/kernel-shared/ulist.c`

- Status: `OK`
- Implements `ulist` operations with linked-list iteration and rbtree-backed uniqueness checks.
- - Lifecycle implementations:

### `sources/base-system/btrfs-progs/kernel-shared/ulist.h`

- Status: `OK`
- Declares `ulist`: a unique `u64` collection with optional auxiliary value, supporting insertion/deletion and iteration.
- - Core types:

### `sources/base-system/btrfs-progs/kernel-shared/uuid-tree.c`

- Status: `OK`
- Implements UUID tree read/write operations: ioctl-based lookup on mounted filesystems and transactional add/remove against UUID tree root for offline or internal updates.
- - Key encoding: `btrfs_uuid_to_key` splits 128-bit UUID into key `objectid` + `offset` with type.

### `sources/base-system/btrfs-progs/kernel-shared/uuid-tree.h`

- Status: `OK`
- Declares interfaces for UUID tree lookups and mutation for mounted and unmounted filesystem workflows.
- - Mounted lookup APIs:

### `sources/base-system/btrfs-progs/kernel-shared/volumes.c`

- Status: `OK`
- Implements btrfs-progs device/chunk control plane: RAID profile metadata, scanned device registry, chunk and dev-extent allocation, logical<->physical mapping, chunk-tree/sys-array ingestion, RAID56 parity-write path,...
- - Global RAID profile table: `btrfs_raid_array[]`.

### `sources/base-system/btrfs-progs/kernel-shared/volumes.h`

- Status: `OK`
- This header defines the core volume/chunk/device data structures and APIs used by btrfs-progs to manage device sets, chunk mapping, RAID profile metadata, and logical-to-physical translation.
- - `struct btrfs_device`: runtime device descriptor (fd, rw state, UUIDs, size/accounting, zoned info, discard cache).

### `sources/base-system/btrfs-progs/kernel-shared/zoned.c`

- Status: `OK`
- Implements zoned-device behavior for btrfs-progs: zone discovery/reporting, zoned superblock read/write mapping, allocatable-zone search, block-group write-pointer recovery, zone reset/wipe operations, and global zone...
- - Device model and queue introspection:

### `sources/base-system/btrfs-progs/kernel-shared/zoned.h`

- Status: `OK`
- Defines zoned-device interfaces and compile-time behavior for btrfs-progs, including zoned model metadata, superblock logging zone layout, and helpers/stubs that gate zoned features.
- - `enum btrfs_zoned_model`: `ZONED_NONE`, `ZONED_HOST_AWARE`, `ZONED_HOST_MANAGED`.


## Integration Notes

- Folder role is inferred from source-tree position, child folders, and direct per-file research notes.
- Use child folder reports for deeper subsystem detail when this folder has many descendants.
- Risk and test signals are inherited from direct file research notes and should be checked at file level for exact evidence.
