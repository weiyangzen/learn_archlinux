# Research: sources/base-system/e2fsprogs/lib/ext2fs/alloc_tables.c

Source group: `group-001531-2f6bff42f7e6`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/base-system/e2fsprogs/lib/ext2fs/Android.bp`
- **Purpose:** Soong build definition for Android’s `libext2fs` shared/static library variants across host/device targets.
- **Important symbols/config:** `cc_library { name: "libext2fs" }`, broad availability flags (`ramdisk`, `vendor`, `recovery`), `unique_host_soname`, Windows target override (`windows_io.c` replaces `unix_io.c`), `test_io.c` still included with TODO comment.
- **Dependencies:** `libext2_com_err`, `libsparse`, `libz`, plus Android-only `libext2_uuid`; header lib `libext2-headers`.
- **Integration role:** Android-side packaging/ABI surface for ext2/ext4 userspace ops (mkfs/fsck/debug tooling dependencies).
- **Risks:** Divergence from upstream `Makefile.in` object list (feature skew); target-specific source exclusion can hide platform regressions.
- **Study notes:** Compare this source list against autotools build to identify Android-specific behavior.

### `sources/base-system/e2fsprogs/lib/ext2fs/Makefile.in`
- **Purpose:** Autotools build/install/test orchestration for `libext2fs` and debug/test utilities.
- **Important symbols/config:** large `OBJS/SRCS` lists; conditional knobs (`@..._CMT@`); generated files (`ext2_err.c/h`, `ext2_types.h`, `crc32c_table.h`); `@OS_IO_FILE@`; `check::` test suite; explicit debugfs/e2fsck integration objects.
- **Dependencies:** internal libs (`libcom_err`, `libss`, `libe2p`, uuid/blkid/support), tool generators (`compile_et`, `mk_cmds`, `config.status`), Unicode UCD sources for `utf8data.h`.
- **Integration role:** Canonical non-Android build graph and test entrypoint for this directory.
- **Risks:** Manual dependency blocks are fragile; many conditional objects make feature parity hard; platform hacks (`windows_io` comment) indicate maintenance debt.
- **Study notes:** Treat as authoritative for optional feature gates and generated artifacts when reconciling downstream builds.

### `sources/base-system/e2fsprogs/lib/ext2fs/alloc.c`
- **Purpose:** Core inode/block/range allocation logic and allocation callbacks.
- **Important symbols/config:** `ext2fs_new_inode`, `ext2fs_new_block3`, `ext2fs_alloc_block3`, `ext2fs_new_range`, `ext2fs_alloc_range`; uninit-bit handling via `ext2fs_clear_block_uninit` and `check_inode_uninit`; callback hooks `get_alloc_block`, `get_alloc_block2`, `new_range`.
- **Dependencies:** inode/block bitmaps, group descriptor checksum/flags, extent APIs (`ext2fs_extent_*`), io zeroing (`io_channel_write_blk64`, `ext2fs_zero_blocks2`), allocation stats.
- **Integration role:** central allocator used by higher-level inode growth, metadata placement, bad-block inode updates, bmap path.
- **Risks:** callback recursion guards indicate reentrancy hazards; partial updates rely on caller follow-up stats/marking; wraparound scans may be expensive on fragmented fs.
- **Study notes:** Flag semantics (`FIXED_GOAL`, `MIN_LENGTH`, zeroing) are key for callers expecting contiguous preallocation behavior.

### `sources/base-system/e2fsprogs/lib/ext2fs/alloc_sb.c`
- **Purpose:** Reserve superblock/group-descriptor metadata blocks during fs initialization.
- **Important symbols/config:** `ext2fs_reserve_super_and_bgd`, `ext2fs_reserve_super_and_bgd2`; handles meta_bg vs traditional descriptor placement.
- **Dependencies:** `ext2fs_super_and_bgd_loc2`, block bitmap marking/range marking, block counting helpers.
- **Integration role:** mke2fs-time metadata reservation and free-space accounting bootstrap.
- **Risks:** legacy return value (`free blocks`) is acknowledged as misleading under `flex_bg`; callers must not overtrust it.
- **Study notes:** Prefer `_bgd2` variant when accurate descriptor-block usage count is required.

### `sources/base-system/e2fsprogs/lib/ext2fs/alloc_stats.c`
- **Purpose:** Update inode/block allocation bitmaps plus per-group and superblock counters.
- **Important symbols/config:** `ext2fs_inode_alloc_stats2`, `ext2fs_block_alloc_stats2`, range variant `ext2fs_block_alloc_stats_range`; callback hooks for stats observers.
- **Dependencies:** bitmap ops, group descriptor accessors, checksum update, cluster ratio math.
- **Integration role:** consistency point between low-level allocation decisions and persisted accounting state.
- **Risks:** wrong `inuse` sign or range/cluster mismatch can silently skew free counts; relies on caller correctness for boundaries.
- **Study notes:** range version normalizes `inuse` to ±1 and iterates group boundaries carefully; useful pattern for bulk updates.

### `sources/base-system/e2fsprogs/lib/ext2fs/alloc_tables.c`
- **Purpose:** Allocate block/inode bitmaps and inode tables for groups, especially flex_bg layouts.
- **Important symbols/config:** `flexbg_offset`, `ext2fs_allocate_group_table`, `ext2fs_allocate_tables`; stride/flex_bg heuristics, table contiguity logic.
- **Dependencies:** free-block search (`ext2fs_get_free_blocks2`), descriptor loc setters, block bitmap marking, group/super free-count updates, progress callbacks.
- **Integration role:** mkfs metadata layout engine for per-group table placement.
- **Risks:** TODO/FIXME about backup descriptor overlap in flex_bg; heuristics may degrade on constrained/fragmented devices.
- **Study notes:** flex_bg path directly updates counts in donor groups, not just target group.

### `sources/base-system/e2fsprogs/lib/ext2fs/atexit.c`
- **Purpose:** Internal exit-handler registry for normal process termination.
- **Important symbols/config:** `ext2fs_add_exit_fn`, `ext2fs_remove_exit_fn`, static `handle_exit`; duplicate registration prevention.
- **Dependencies:** libc `atexit`, ext2fs memory helpers.
- **Integration role:** shared cleanup mechanism for long-lived ext2fs consumers/tools.
- **Risks:** `ext2fs_remove_exit_fn` appears to shift entries but not decrement `nr_items` (possible stale slot behavior); no thread safety.
- **Study notes:** handlers execute LIFO and only on normal `exit()` path.

### `sources/base-system/e2fsprogs/lib/ext2fs/badblocks.c`
- **Purpose:** Ordered u32 list implementation used for bad blocks (and similar tracking lists).
- **Important symbols/config:** list create/copy/add/find/test/del, iterator API, equality/count helpers; magic checks enforce type safety.
- **Dependencies:** ext2fs memory allocators and magic constants.
- **Integration role:** generic sorted set backing badblock inode population and related workflows.
- **Risks:** O(n) insertion/memmove for large lists; assumes 32-bit element domain; no locking.
- **Study notes:** binary search lookup plus sorted insertion avoids duplicates and keeps deterministic order.

### `sources/base-system/e2fsprogs/lib/ext2fs/bb_compat.c`
- **Purpose:** Legacy badblocks API shim to `ext2fs_*` functions.
- **Important symbols/config:** wrappers like `badblocks_list_create/add/test/iterate`.
- **Dependencies:** badblocks core APIs.
- **Integration role:** ABI/source compatibility for older callers.
- **Risks:** minimal logic, but can hide modernization opportunities if used broadly.
- **Study notes:** good indicator of public API transition history.

### `sources/base-system/e2fsprogs/lib/ext2fs/bb_inode.c`
- **Purpose:** Rebuild and update the special bad-block inode (`EXT2_BAD_INO`).
- **Important symbols/config:** `ext2fs_update_bb_inode`, callback walkers `clear_bad_block_proc` / `set_bad_block_proc`; tracks/reuses indirect blocks.
- **Dependencies:** block iterator, badblocks iterator, block alloc/free stats, inode read/write and timestamp helpers, raw I/O writes.
- **Integration role:** materializes logical badblock list into on-disk inode mapping.
- **Risks:** file header warns about high mutation surface and inconsistency risk on error; abort paths can leave mixed old/new state.
- **Study notes:** marks bad blocks allocated before appending to avoid allocating bad blocks as indirect metadata.

### `sources/base-system/e2fsprogs/lib/ext2fs/bitmaps.c`
- **Purpose:** High-level allocation/manipulation wrappers for inode/block bitmaps (32-bit and 64-bit backends).
- **Important symbols/config:** `ext2fs_allocate_inode_bitmap`, `ext2fs_allocate_block_bitmap`, `ext2fs_allocate_subcluster_bitmap`; resize/fudge/range getters/setters.
- **Dependencies:** generic bitmap core (`gen_bitmap*`), feature flags (`64BITS`, journal dev, bigalloc), cluster conversions.
- **Integration role:** canonical creation and compatibility gateway for all bitmap users.
- **Risks:** legacy bitmap mode hard-limits large filesystems; per-cluster vs per-block semantics can confuse callers.
- **Study notes:** subcluster bitmap is required for metadata tracking under bigalloc.

### `sources/base-system/e2fsprogs/lib/ext2fs/bitops.c`
- **Purpose:** Primitive bit set/clear/test and bitcount implementations.
- **Important symbols/config:** 32/64-bit bit ops, `ext2fs_bitcount`, `ext2fs_warn_bitmap`.
- **Dependencies:** basic types and optional `com_err`.
- **Integration role:** low-level substrate used by all bitmap backends and helpers.
- **Risks:** assumes caller bounds correctness; warning path compiled out with `OMIT_COM_ERR`.
- **Study notes:** includes popcount implementations without compiler intrinsics for portability.

### `sources/base-system/e2fsprogs/lib/ext2fs/bitops.h`
- **Purpose:** Endianness conversion macros plus inline bitmap API layer.
- **Important symbols/config:** `ext2fs_cpu_to_le/be*`, inline wrappers for mark/test/range/find; `NO_INLINE_FUNCS` dual-mode declarations.
- **Dependencies:** generic bitmap APIs (`gen_bitmap.c`, `gen_bitmap64.c`) and ext2 type system.
- **Integration role:** performance/ABI bridge exposing uniform bitmap APIs over multiple backend representations.
- **Risks:** heavy macro/inline surface can obscure call-site behavior; duplicate declarations exist (minor maintenance smell).
- **Study notes:** key include for understanding 32-bit vs 64-bit API compatibility.

### `sources/base-system/e2fsprogs/lib/ext2fs/blkmap64_ba.c`
- **Purpose:** Dense bitarray backend implementing `ext2_bitmap_ops`.
- **Important symbols/config:** private `bitarray` storage, ops table `ext2fs_blkmap64_bitarray`, optimized `find_first_zero/set`.
- **Dependencies:** bit primitives, generic bitmap interface, memory helpers.
- **Integration role:** default/simple backend with predictable memory layout and fast contiguous scans.
- **Risks:** memory scales with bitmap span (`real_end-start`), potentially large for huge sparse filesystems.
- **Study notes:** extent test-clear logic carefully handles byte-alignment for fast zero-range checks.

### `sources/base-system/e2fsprogs/lib/ext2fs/blkmap64_rb.c`
- **Purpose:** Sparse rb-tree bitmap backend using extents of set bits.
- **Important symbols/config:** `struct bmap_rb_extent`, cursor caches (`wcursor/rcursor`), insertion/removal merge/split logic, ops table `ext2fs_blkmap64_rbtree`.
- **Dependencies:** `rbtree.h`, memory helpers, generic bitmap ops contract.
- **Integration role:** alternative backend for sparse workloads with reduced memory footprint.
- **Risks:** algorithmic complexity and cursor correctness are subtle; debug checks exist but only under debug macro.
- **Study notes:** good case study in sparse bitmap tradeoffs vs bitarray backend.

### `sources/base-system/e2fsprogs/lib/ext2fs/blknum.c`
- **Purpose:** 64-bit block/group/count accessors and descriptor field getters/setters.
- **Important symbols/config:** group math (`ext2fs_group_of_blk2`, first/last block), super counters (`*_count[_set/_add]`), group descriptor field accessors, inode size/blocks helpers.
- **Dependencies:** superblock feature checks (64bit, huge_file, large_file/largedir), descriptor read path via io channel.
- **Integration role:** shared numeric and on-disk field abstraction used throughout allocator/checker/flush paths.
- **Risks:** static buffer in on-demand `ext2fs_group_desc` read path is not thread-safe/reentrant.
- **Study notes:** central place where 32/64-bit packing rules and feature-gated high fields are enforced.

### `sources/base-system/e2fsprogs/lib/ext2fs/block.c`
- **Purpose:** Recursive block iterator across direct/indirect/triple-indirect and extent-based inode layouts.
- **Important symbols/config:** `ext2fs_block_iterate3` (primary API), compatibility wrappers `iterate2/iterate`; flags (`READ_ONLY`, `APPEND`, `DEPTH_TRAVERSE`, `DATA_ONLY`, `NO_LARGE`).
- **Dependencies:** inode I/O, indirect block read/write, extent APIs, callback protocol (`BLOCK_CHANGED/ABORT/ERROR`).
- **Integration role:** foundational traversal primitive used by repair, relocation, badblock, and debug tools.
- **Risks:** callback side effects can violate read-only mode (guarded); mixed legacy+extent logic is complex and error-prone.
- **Study notes:** reference offsets/ref_block semantics are important for callers that rewrite pointers.

### `sources/base-system/e2fsprogs/lib/ext2fs/bmap.c`
- **Purpose:** Logical-to-physical mapping and optional allocation/zeroing for inode blocks.
- **Important symbols/config:** `ext2fs_bmap2` (64-bit core), `ext2fs_bmap` (32-bit wrapper), extent path `extent_bmap`, indirect helpers, flags (`BMAP_ALLOC`, `BMAP_SET`, `BMAP_ZERO`, `BMAP_UNINIT`).
- **Dependencies:** allocation routines, extent engine, inode read/write, I/O block access.
- **Integration role:** block map service used by file/block mutation paths and metadata management.
- **Risks:** mixed old indirect and extent codepaths; allocating during map queries depends on flags and can unexpectedly mutate state.
- **Study notes:** bigalloc implied-cluster lookup is a critical nuance for sparse-cluster correctness.

### `sources/base-system/e2fsprogs/lib/ext2fs/bmap64.h`
- **Purpose:** Defines 64-bit generic bitmap object and backend ops vtable.
- **Important symbols/config:** `ext2fs_struct_generic_bitmap_64`, `ext2_bitmap_ops` methods, bitmap type macros (`EXT2FS_IS_32/64_BITMAP`), optional stats structs.
- **Dependencies:** backend implementations (`blkmap64_ba`, `blkmap64_rb`) and generic bitmap caller code.
- **Integration role:** contract layer enabling interchangeable bitmap storage strategies.
- **Risks:** backend must honor all hooks for correctness; partial implementations can degrade performance or semantics.
- **Study notes:** understand this interface before modifying any bitmap backend behavior.

### `sources/base-system/e2fsprogs/lib/ext2fs/bmove.c`
- **Purpose:** Relocate data/metadata blocks that collide with a reserved set.
- **Important symbols/config:** `ext2fs_move_blocks`, per-block callback `process_block`; optional directory block list capture via `EXT2_BMOVE_GET_DBLIST`.
- **Dependencies:** inode scan, block iterator, reserve/allocation bitmaps, block I/O copy, dblist APIs.
- **Integration role:** used during layout transformations where specific blocks must be vacated.
- **Risks:** full inode traversal and block copying are expensive; relocation failure mid-run can leave partial movement.
- **Study notes:** relies on alloc_map tracking to avoid reusing newly moved targets.

### `sources/base-system/e2fsprogs/lib/ext2fs/brel.h`
- **Purpose:** Abstract interface for block relocation table backends.
- **Important symbols/config:** `ext2_block_relocate_entry`, `ext2_block_relocation_table` function pointers (`put/get/iter/move/delete/free`), owner/ref flags.
- **Dependencies:** none beyond ext2 types and error codes.
- **Integration role:** pluggable metadata for tracking old→new block mappings during relocation passes.
- **Risks:** backend quality varies; API has minimal built-in invariants.
- **Study notes:** mostly a strategy interface; concrete behavior depends on implementation like `brel_ma.c`.

### `sources/base-system/e2fsprogs/lib/ext2fs/brel_ma.c`
- **Purpose:** In-memory array-backed implementation of `ext2_brel`.
- **Important symbols/config:** `ext2fs_brel_memarray_create`; operations `bma_put/get/next/move/delete/free`; stores direct index by old block.
- **Dependencies:** `brel.h`, ext2fs memory helpers.
- **Integration role:** simple relocation map backend.
- **Risks:** O(max_block) memory footprint; source comments acknowledge it is not ideal and “not really used yet”.
- **Study notes:** suitable for small datasets/testing, weak for very large filesystems.

### `sources/base-system/e2fsprogs/lib/ext2fs/check_desc.c`
- **Purpose:** Validate group descriptor block/inode bitmap/table placements.
- **Important symbols/config:** `ext2fs_check_desc`; uses temporary subcluster bitmap and `ext2fs_reserve_super_and_bgd`.
- **Dependencies:** descriptor accessors, reserve logic, bitmap allocation/marking, flex_bg checks.
- **Integration role:** structural sanity check during fs open/repair workflows.
- **Risks:** assumes descriptor info is trustworthy enough to traverse; catches overlap/out-of-range but not all semantic corruption.
- **Study notes:** subcluster bitmap use avoids bigalloc granularity mistakes for metadata blocks.

### `sources/base-system/e2fsprogs/lib/ext2fs/closefs.c`
- **Purpose:** Flush, write superblocks/group descriptors, and close filesystem context.
- **Important symbols/config:** sparse-super logic (`ext2fs_bg_has_super`), location calc (`ext2fs_super_and_bgd_loc2`), main commit path `ext2fs_flush2`, close path `ext2fs_close2`.
- **Dependencies:** bitmap writer hook, checksum setters, io channel flush/write, endian swap helpers, MMP stop, progress callbacks.
- **Integration role:** final consistency/commit boundary for all mutating operations.
- **Risks:** complex write ordering and feature interactions (meta_bg, journal_dev, master-only flags); partial flush failure can leave mixed on-disk state.
- **Study notes:** `write_primary_superblock` supports partial byte updates when backend can do `write_byte`, minimizing races on mounted fs.

