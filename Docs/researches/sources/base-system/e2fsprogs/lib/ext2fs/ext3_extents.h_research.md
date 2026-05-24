# Research: sources/base-system/e2fsprogs/lib/ext2fs/ext3_extents.h

Source group: `group-001533-7c4f550a32e4`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/base-system/e2fsprogs/lib/ext2fs/ext2fs.h`
- **Purpose:** Public core API header for `libext2fs`; defines filesystem handle layout, type aliases, feature flags, iterator contracts, and almost all exported function prototypes.
- **Important symbols/config:** `struct struct_ext2_filsys`, `EXT2_FLAG_*`, feature support masks (`EXT2_LIB_FEATURE_*`), extent and dirent iterator flags, inode time helpers (`ext2fs_inode_xtime_*`), cluster translation macros, inline memory/bitmap/helper utilities.
- **Dependencies:** `ext2_fs.h`, `ext3_extents.h`, `ext2_io.h`, `ext2_err.h`, `com_err`, `hashmap.h`, endian/bitops helpers; compile-time gates like `CONFIG_MMP`, `CONFIG_TDB`, `EXT2_FLAT_INCLUDES`.
- **Integration role:** Central ABI contract used by all other `.c` units and external consumers (e2fsck, mke2fs, debugfs, etc.); controls binary compatibility and feature negotiation.
- **Risks:** Very high change blast radius; flag misuse can corrupt metadata; mixed 32/64-bit APIs (`blk_t` vs `blk64_t`) are easy to misuse; inline helpers can hide side effects.
- **Study notes:** Start by mapping APIs by subsystem (alloc, inode, extent, xattr, bitmap, checksum); track which flags imply writeback/consistency requirements.

## `sources/base-system/e2fsprogs/lib/ext2fs/ext2fs.pc.in`
- **Purpose:** `pkg-config` template for downstream build integration.
- **Important symbols/config:** `Requires.private: com_err`, include paths (`-I${includedir}/ext2fs -I${includedir}`), link flag `-lext2fs`.
- **Dependencies:** Autoconf substitutions (`@prefix@`, `@libdir@`, `@E2FSPROGS_VERSION@`).
- **Integration role:** Ensures correct compile/link flags for consumers.
- **Risks:** Misconfigured paths/version propagate broken builds or wrong ABI linkage.
- **Study notes:** Verify generated `.pc` in install artifacts when packaging.

## `sources/base-system/e2fsprogs/lib/ext2fs/ext2fsP.h`
- **Purpose:** Private internal header augmenting public API with internal structs/utilities.
- **Important symbols/config:** internal list/cache structs (`ext2_struct_u32_list`, `ext2_inode_cache`), progress ops (`ext2fs_progress_ops`), NLS interfaces, bitmap internal ops, `EXT2FS_MAX_NESTED_LINKS`.
- **Dependencies:** Includes `ext2fs.h`; relies on system `mode_t`, `S_ISBLK/S_ISCHR`.
- **Integration role:** Shared internal contract across implementation units; not for external ABI.
- **Risks:** Private struct drift can break internal assumptions; disk-device detection differs on FreeBSD vs others.
- **Study notes:** Useful map for locating implementation ownership of internal helpers and state machines.

## `sources/base-system/e2fsprogs/lib/ext2fs/ext3_extents.h`
- **Purpose:** On-disk extent tree layout definitions/macros (shared conceptual model with kernel ext4 extent format).
- **Important symbols/config:** `ext3_extent{,_idx,_header,_tail}`, `EXT_INIT_MAX_LEN`, `EXT_UNINIT_MAX_LEN`, pointer arithmetic macros (`EXT_FIRST_EXTENT`, `EXT_LAST_INDEX`).
- **Dependencies:** endian helpers/types from ext2 headers.
- **Integration role:** Serialization/deserialization contract used by extent traversal/modification code.
- **Risks:** Struct packing/endian misuse can cause silent metadata corruption; `ee_len` initialized/uninitialized encoding is subtle.
- **Study notes:** Memorize `ee_len` MSB semantics and header `eh_depth/eh_entries/eh_max` invariants.

## `sources/base-system/e2fsprogs/lib/ext2fs/ext4_acl.h`
- **Purpose:** Defines ext4 ACL on-disk and xattr ACL wire formats.
- **Important symbols/config:** ACL tags/types, `ext4_acl_entry(_short)`, `ext4_acl_header`, POSIX xattr ACL version structs.
- **Dependencies:** little-endian integer typedefs, GCC pragma guards for zero-length arrays.
- **Integration role:** Used by xattr conversion logic (`ext_attr.c`) for ACL read/write translation.
- **Risks:** Wrong version/tag handling leads to invalid ACLs or rejected attributes.
- **Study notes:** Distinguish compact disk ACL (`EXT4_ACL_VERSION`) from POSIX xattr ACL (`POSIX_ACL_XATTR_VERSION`).

## `sources/base-system/e2fsprogs/lib/ext2fs/ext_attr.c`
- **Purpose:** Full extended attribute subsystem: hash, read/write, inline-vs-block storage, EA inode support, ACL format conversion, xattr handle APIs.
- **Important symbols/config:** `ext2_xattr_handle`, `ext2fs_xattr_{get,set,remove,read,write}`, hash routines (`ext2fs_ext_attr_hash_entry3`), CoW prep (`prep_ea_block_for_write`), EA inode ref/hash packing into inode time/version fields.
- **Dependencies:** `ext2_ext_attr.h`, `ext4_acl.h`, inode/file APIs, checksum APIs, block alloc/stats, inline data support.
- **Integration role:** Connects inode metadata, external EA blocks, and optional EA-inode feature into consistent CRUD behavior.
- **Risks:** High complexity and many corruption checks; refcount/update ordering errors can leak blocks or orphan EA inodes; ACL conversion failures return `EINVAL`; checksum and endianness paths are delicate.
- **Study notes:** Trace lifecycle: open handle → read sources (ibody + block) → mutate sorted array → write back with CoW/refcount updates.

## `sources/base-system/e2fsprogs/lib/ext2fs/extent.c`
- **Purpose:** Extent-tree engine: open/traverse/update/split/delete/fix parent indexes/checksum repair/block counting.
- **Important symbols/config:** `ext2_extent_handle`, `ext2fs_extent_get/goto/replace/insert/delete/fix_parents`, `extent_node_split`, `ext2fs_extent_header_verify`.
- **Dependencies:** extent on-disk structs/macros, inode I/O, block allocator, checksum helpers, I/O channel.
- **Integration role:** Core metadata mutation layer used by fallocate, bmap, punch, file writes, and fsck-like tools.
- **Risks:** Tree-manipulation corner cases (split at EOF, parent index adjustments, rollback paths) are corruption-prone; checksum error handling depends on `EXT2_FLAG_IGNORE_CSUM_ERRORS`.
- **Study notes:** Study traversal state (`path->left/curr/visit_num`) first; then understand split/insert/delete invariants.

## `sources/base-system/e2fsprogs/lib/ext2fs/fallocate.c`
- **Purpose:** Extent-aware preallocation/remapping logic, including cluster alignment and init/uninit extent policy.
- **Important symbols/config:** `ext2fs_fallocate`, flags (`EXT2_FALLOCATE_*`), `ext_falloc_helper`, `claim_range`.
- **Dependencies:** extent APIs, range allocator (`ext2fs_new_range`), cluster macros, block stats/inode block accounting, zeroing helpers.
- **Integration role:** High-level API for reserving/initializing file space while preserving extent quality and accounting.
- **Risks:** Complex state transitions across left/right adjacency and implied cluster allocation; incorrect EOF/cluster handling can misaccount blocks or create mapping inconsistencies.
- **Study notes:** Follow decision order: merge both sides → grow left/right → implied cluster edges → allocate anywhere.

## `sources/base-system/e2fsprogs/lib/ext2fs/fast_commit.h`
- **Purpose:** Shared fast-commit on-disk TLV definitions and reason codes; intended to stay byte-identical with kernel header.
- **Important symbols/config:** `EXT4_FC_TAG_*`, TLV structs (`ext4_fc_tl`, head/tail/add/del/inode/dentry payloads), `tag2str`, `ext4_fc_tag_len`.
- **Dependencies:** `jfs_compat.h` types/endian helpers.
- **Integration role:** Decoding/encoding fast-commit records for userspace tooling compatibility with kernel journal semantics.
- **Risks:** Any divergence from kernel copy breaks replay/inspection compatibility.
- **Study notes:** Treat as wire-format spec; avoid local “cleanup” edits.

## `sources/base-system/e2fsprogs/lib/ext2fs/fiemap.h`
- **Purpose:** Userspace copy of FIEMAP ioctl structs/flags and ext4 cache-related ioctl constants.
- **Important symbols/config:** `struct fiemap`, `struct fiemap_extent`, `FIEMAP_FLAG_*`, `FIEMAP_EXTENT_*`, optional ioctl defines if absent.
- **Dependencies:** Linux ioctl macros/types.
- **Integration role:** Enables querying extent maps and extent-status cache state from tooling.
- **Risks:** ABI mismatch with kernel headers on older/newer systems; zero-length array compatibility quirks.
- **Study notes:** Keep in sync with kernel UAPI expectations when touching flags/struct fields.

## `sources/base-system/e2fsprogs/lib/ext2fs/fileio.c`
- **Purpose:** File-like read/write/seek/truncate API over ext2/ext4 inodes, including inline-data support and optional block dedup sharing mode.
- **Important symbols/config:** `struct ext2_file`, buffered block state machine (`sync_buffer_position`, `load_buffer`, `ext2fs_file_flush`), inline handlers, `ext2fs_file_set_size2`.
- **Dependencies:** bmap APIs, inline-data APIs, inode writeback, zero/punch helpers, SHA512 + hashmap for `EXT2_FLAG_SHARE_DUP`.
- **Integration role:** Convenience layer used by higher-level metadata/data routines (including xattr EA inode data path).
- **Risks:** Dedup/share path (`BMAP_SET` + shared physical block) is subtle for accounting and integrity; inline-data expansion path requires inode reload; partial-write buffering must flush correctly.
- **Study notes:** Track invariants of `file->pos`, `blockno`, `physblock`, and buffer dirty/valid flags.

## `sources/base-system/e2fsprogs/lib/ext2fs/finddev.c`
- **Purpose:** Discover block-device pathname by `dev_t` via breadth-first directory scan.
- **Important symbols/config:** `ext2fs_find_block_device`, BFS with depth cap `EXT2FS_MAX_NESTED_LINKS`, helper dir list management.
- **Dependencies:** POSIX dir/stat APIs; private disk-device predicate (`ext2fsP_is_disk_device`).
- **Integration role:** Utility for mapping device numbers to paths in tools/debug flows.
- **Risks:** Expensive scan on large `/dev` trees; fixed path buffer size (`1024`) and depth cap can miss devices.
- **Study notes:** Behavior is best-effort, not authoritative device database lookup.

## `sources/base-system/e2fsprogs/lib/ext2fs/flushb.c`
- **Purpose:** Sync and optional kernel buffer-cache flush wrapper around platform ioctls.
- **Important symbols/config:** `ext2fs_sync_device(fd, flushb)`, Linux `BLKFLSBUF`/`FDFLUSH` fallbacks.
- **Dependencies:** `fsync`, `ioctl`, platform ioctl definitions.
- **Integration role:** Durability helper during close/flush/test workflows.
- **Risks:** Flush ioctl availability is platform/kernel-dependent; behavior beyond `fsync` is non-portable.
- **Study notes:** Treat `flushb` as optional stress/benchmark knob, not guaranteed semantics.

## `sources/base-system/e2fsprogs/lib/ext2fs/freefs.c`
- **Purpose:** Destruction/cleanup for filesystem handle and related dynamic structures.
- **Important symbols/config:** `ext2fs_free`, `ext2fs_u32_list_free`, `ext2fs_badblocks_list_free`, `ext2fs_free_dblist`.
- **Dependencies:** I/O channel close, bitmap/list/cache/hashmap free helpers.
- **Integration role:** Central teardown path preventing leaks and dangling pointers.
- **Risks:** Must tolerate partially initialized handles; ordering matters for `image_io` vs `io`; hidden side-effect call `ext2fs_zero_blocks2(NULL,...)` is non-obvious.
- **Study notes:** Use as reference for ownership model of `ext2_filsys` fields.

## `sources/base-system/e2fsprogs/lib/ext2fs/gen_bitmap.c`
- **Purpose:** Generic 32-bit bitmap backend with compatibility bridge to 64-bit bitmap API.
- **Important symbols/config:** `ext2fs_struct_generic_bitmap_32`, mark/test/unmark/get-range/set-range/resize/compare/find-first helpers, `ext2fs_mem_is_zero`.
- **Dependencies:** bitops, com_err warning infrastructure, 64-bit bitmap shims (`ext2fs_*_generic_bmap`).
- **Integration role:** Foundational allocation/accounting primitive used by inode/block bitmap operations.
- **Risks:** Range checks and start/end/real_end semantics are easy to get wrong; mixed 32/64 bitmap dispatch can mask misuse; compare logic includes tail-bit special handling.
- **Study notes:** Understand `start/end/real_end` distinction and padding behavior before modifying allocation logic.

