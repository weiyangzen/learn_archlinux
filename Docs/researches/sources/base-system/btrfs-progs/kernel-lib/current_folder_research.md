# Folder Research: sources/base-system/btrfs-progs/kernel-lib

This folder-level research note was generated from completed per-file research artifacts.

## Coverage

- Direct files: 17
- Recursive files: 17
- Direct child folders: 0

## Direct Child Folders

- None

## Direct File Signals

### `sources/base-system/btrfs-progs/kernel-lib/bitmap.h`

- Status: `OK`
- Provides a minimal userspace bitmap helper layer for btrfs-progs, mainly allocation/free and bit-counting (`bitmap_weight`) over `unsigned long` bitmaps.
- - `bitmap_zalloc(nbits)`: allocates zeroed bitmap storage using `BITS_TO_LONGS`.

### `sources/base-system/btrfs-progs/kernel-lib/bitops.h`

- Status: `OK`
- Implements userspace-compatible bit operations and bit scanning helpers modeled after Linux kernel `bitops`, including popcount, first/next set/zero-bit search, and little-endian bit-search variants.
- - Sizing/index macros: `BITS_TO_LONGS`, `BITS_TO_U64`, `BIT_MASK`, `BIT_WORD`.

### `sources/base-system/btrfs-progs/kernel-lib/interval_tree_generic.h`

- Status: `OK`
- Macro-template for generating interval-tree implementations on top of augmented red-black trees.
- - `INTERVAL_TREE_DEFINE(...)`: emits full insert/remove/query/iteration functions for a caller-provided node type.

### `sources/base-system/btrfs-progs/kernel-lib/list.h`

- Status: `OK`
- Provides the full Linux-style intrusive linked list API for userspace btrfs-progs: doubly-linked `list_head`, hash list (`hlist`), mutation helpers, and iteration macros.
- - Core structs: `struct list_head`, `struct hlist_head`, `struct hlist_node`.

### `sources/base-system/btrfs-progs/kernel-lib/list_sort.c`

- Status: `OK`
- Implements stable merge-sort for intrusive doubly-linked lists (`struct list_head`) in btrfs-progs.
- - `list_sort(priv, head, cmp)`: exported sort entry point.

### `sources/base-system/btrfs-progs/kernel-lib/list_sort.h`

- Status: `OK`
- Declares the public list sorting interface used by btrfs-progs.
- - Forward declaration: `struct list_head`.

### `sources/base-system/btrfs-progs/kernel-lib/mktables.c`

- Status: `OK`
- Build-time generator program that emits RAID6 Galois Field lookup tables as C source.
- - GF math helpers: `gfmul(a,b)`, `gfpow(a,b)` over GF(2^8) polynomial arithmetic.

### `sources/base-system/btrfs-progs/kernel-lib/overflow.h`

- Status: `OK`
- Provides overflow-safe arithmetic helpers and size-composition macros adapted from Linux kernel overflow utilities.
- - Type limit helpers: `type_max(T)`, `type_min(T)`, `is_signed_type(type)`.

### `sources/base-system/btrfs-progs/kernel-lib/raid56.c`

- Status: `OK`
- Implements RAID5/RAID6 parity generation and data recovery routines used by btrfs-progs in userspace.
- - SIMD-neutral byte-lane math helpers: `SHLBYTE`, `MASK`, and native unaligned access wrappers (`get_unaligned_native`, `put_unaligned_native`).

### `sources/base-system/btrfs-progs/kernel-lib/raid56.h`

- Status: `OK`
- Declares RAID5/RAID6 parity/recovery APIs and external GF lookup tables used by userspace RAID56 logic.
- - API declarations:

### `sources/base-system/btrfs-progs/kernel-lib/rbtree.c`

- Status: `OK`
- Provides userspace implementation of Linux red-black tree core algorithms: insert balancing, erase balancing, traversal, replacement, and postorder iteration.
- - Core balancing internals:

### `sources/base-system/btrfs-progs/kernel-lib/rbtree.h`

- Status: `OK`
- Declares rbtree core API and provides inline helpers/macros for linking, searching, insertion convenience, and cached-leftmost handling.
- - Core macros: `rb_parent`, `rb_entry`, `RB_EMPTY_ROOT`, `RB_EMPTY_NODE`, `RB_CLEAR_NODE`.

### `sources/base-system/btrfs-progs/kernel-lib/rbtree_augmented.h`

- Status: `OK`
- Adds augmented-data support for rbtrees, allowing subtree metadata maintenance across insert/erase/rotation.
- - `struct rb_augment_callbacks` with `propagate`, `copy`, `rotate` hooks.

### `sources/base-system/btrfs-progs/kernel-lib/rbtree_types.h`

- Status: `OK`
- Defines base rbtree node/root data structures and root initializer macros.
- - `struct rb_node` with packed `__rb_parent_color` plus `rb_left`/`rb_right` children.

### `sources/base-system/btrfs-progs/kernel-lib/sizes.h`

- Status: `OK`
- Defines canonical power-of-two size constants (`SZ_*`) from bytes through gigabytes.
- - Byte to 512-byte constants: `SZ_1 ... SZ_512`.

### `sources/base-system/btrfs-progs/kernel-lib/tables.c`

- Status: `OK`
- This per-file research document was synthesized from completed oversized-file chunk reports.
- Source path: `sources/base-system/btrfs-progs/kernel-lib/tables.c`

### `sources/base-system/btrfs-progs/kernel-lib/trace.h`

- Status: `OK`
- Provides no-op trace hook stubs to satisfy tracing call sites in userspace builds where kernel trace infrastructure is absent.
- - Stubbed inline trace functions for workqueue lifecycle, extent state alloc/free, extent bit operations, and COW block events.


## Integration Notes

- Folder role is inferred from source-tree position, child folders, and direct per-file research notes.
- Use child folder reports for deeper subsystem detail when this folder has many descendants.
- Risk and test signals are inherited from direct file research notes and should be checked at file level for exact evidence.
