# Research: sources/base-system/e2fsprogs/lib/ext2fs/ext2_ext_attr.h

Source group: `group-001532-e70bef5f4fcc`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/base-system/e2fsprogs/lib/ext2fs/compiler.h`
- **Purpose:** Compiler-compat utility macros for ext2fs internals.
- **Important symbols/configuration:** `__GNUC_PREREQ(maj,min)` version test; `container_of(ptr,type,member)` with GNU `typeof` fast-path and portable fallback.
- **Dependencies:** `<stddef.h>` for `offsetof`; GNU C extensions when `__GNUC__` is defined.
- **Integration role:** Shared low-level helper header used by internal data-structure code.
- **Risks:** `container_of` assumes `ptr` is a valid pointer to `member` inside `type`; misuse causes undefined behavior.

## `sources/base-system/e2fsprogs/lib/ext2fs/crc16.c`
- **Purpose:** CRC-16 implementation (poly `0x8005`) for legacy checksum paths.
- **Important symbols/configuration:** `crc16_table[256]`; `ext2fs_crc16(crc, buffer, len)`.
- **Dependencies:** `ext2_types.h` for `__u16`; `crc16.h` typedef/API.
- **Integration role:** Used by older ext* metadata checksum logic (not metadata_csum CRC32C path).
- **Risks:** Historical PPC sign-extension issue is worked around by using `crc16_t` as `unsigned int`; callers must treat return as low 16 bits.

## `sources/base-system/e2fsprogs/lib/ext2fs/crc16.h`
- **Purpose:** Public declaration for CRC-16 routine and checksum type.
- **Important symbols/configuration:** `typedef unsigned int crc16_t`; `ext2fs_crc16(...)`.
- **Dependencies:** None beyond standard C declarations.
- **Integration role:** Included by checksum modules (`csum.c`) and any legacy CRC16 consumers.
- **Risks:** `crc16_t` width is intentionally wider than 16 bits; code must mask/interpret correctly.

## `sources/base-system/e2fsprogs/lib/ext2fs/crc32c.c`
- **Purpose:** CRC32/CRC32C engine with multiple algorithm variants (bitwise, table, slice-by-4/8).
- **Important symbols/configuration:** `ext2fs_crc32c_le`, `ext2fs_crc32_be`, `crc32_le_generic`, `crc32_be_generic`, `crc32_body`; compile-time `CRC_LE_BITS` / `CRC_BE_BITS`; endian conversion macros.
- **Dependencies:** `crc32c_defs.h`, `crc32c_table.h`, `ext2fs.h`, `config.h`.
- **Integration role:** Core checksum primitive used by metadata checksum code (`csum.c`) and ext4 metadata validation/update.
- **Risks:** Behavior depends on compile-time bit settings and endianness macros; correctness sensitive to table/polynomial pairing and byte-order conversions.

## `sources/base-system/e2fsprogs/lib/ext2fs/crc32c_defs.h`
- **Purpose:** CRC polynomial/constants and tuning knobs for CRC implementation.
- **Important symbols/configuration:** `CRCPOLY_LE/BE`, `CRC32C_POLY_LE/BE`; default `CRC_LE_BITS=64`, `CRC_BE_BITS=64`; compile-time validity checks; `likely/unlikely`.
- **Dependencies:** `uint32_t` type availability.
- **Integration role:** Governs algorithm choice and performance characteristics in `crc32c.c`.
- **Risks:** Wrong overrides of `CRC_*_BITS` can fail compile or produce unintended algorithm/perf behavior.

## `sources/base-system/e2fsprogs/lib/ext2fs/csum.c`
- **Purpose:** Set/verify checksums across many ext2/3/4 on-disk structures.
- **Important symbols/configuration:** `ext2fs_init_csum_seed`; per-structure helpers for superblock, MMP, dir blocks/tails, dx, extents, bitmaps, inodes, group descriptors; dual-mode checksum logic (legacy CRC16 vs metadata_csum CRC32C).
- **Dependencies:** `ext2_fs.h`, `ext2fs.h`, `crc16.h`; many feature checks (`metadata_csum`, `csum_seed`, `ea_inode`, etc.); inode reads and endian helpers.
- **Integration role:** Central integrity layer used during read/verify/write paths across libext2fs.
- **Risks:** Many paths rely on exact little-endian handling and temporarily zeroed checksum fields; feature-flag mismatches or swapped-byte mode mistakes can cause false corruption or missed corruption.

## `sources/base-system/e2fsprogs/lib/ext2fs/dblist.c`
- **Purpose:** Directory-block list container and iteration/sort/manipulation APIs.
- **Important symbols/configuration:** `ext2fs_init_dblist`, `ext2fs_add_dir_block2`, `ext2fs_set_dir_block2`, `ext2fs_dblist_iterate3`, `ext2fs_dblist_sort2`; legacy 32-bit wrappers.
- **Dependencies:** `ext2fsP.h` internals, memory helpers, magic checks.
- **Integration role:** Intermediate index for directory block traversal and maintenance tools.
- **Risks:** Comparator arithmetic casts wider values to `int` (possible overflow-ordering issues on extreme values); legacy `get_last` uses static storage (not thread-safe).

## `sources/base-system/e2fsprogs/lib/ext2fs/dblist_dir.c`
- **Purpose:** Iterate directories via prebuilt dblist entries.
- **Important symbols/configuration:** `ext2fs_dblist_dir_iterate`; callback bridge `db_dir_proc`.
- **Dependencies:** `ext2fs_read_inode`, `ext2fs_inline_data_dir_iterate`, `ext2fs_process_dir_block`.
- **Integration role:** Connects block list traversal with dir-entry parsing callbacks.
- **Risks:** Aborts traversal on inode read/process failures; caller must handle partial iteration semantics.

## `sources/base-system/e2fsprogs/lib/ext2fs/digest_encode.c`
- **Purpose:** Filename-safe 64-symbol digest encoding/decoding utility.
- **Important symbols/configuration:** `lookup_table` (`A-Z a-z 0-9 + ,`); `ext2fs_digest_encode`, `ext2fs_digest_decode`.
- **Dependencies:** `strchr`, `ext2fs.h`.
- **Integration role:** Used where binary digests must be stored/compared in ext2-valid textual form.
- **Risks:** Not RFC base64-compatible; decode rejects trailing residual accumulator (`ac`) and invalid chars, so caller must pass exact encoded length/content.

## `sources/base-system/e2fsprogs/lib/ext2fs/dir_iterate.c`
- **Purpose:** Core directory entry iteration/parsing and record-length encoding/decoding.
- **Important symbols/configuration:** `ext2fs_get_rec_len`, `ext2fs_set_rec_len` (supports large block encodings); `ext2fs_dir_iterate2`; `ext2fs_process_dir_block`; flags controlling inclusion of deleted/empty/checksum entries.
- **Dependencies:** `ext2fs_block_iterate3`, dir block IO, inline-data iteration, checksum-tail formats.
- **Integration role:** Fundamental scanning engine used by multiple directory operations.
- **Risks:** Corruption detection is strict but complex; incorrect flag use can skip entries or mutate/writer paths unexpectedly.

## `sources/base-system/e2fsprogs/lib/ext2fs/dirblock.c`
- **Purpose:** Read/write wrappers for directory blocks with checksum verification/update and endian swab support.
- **Important symbols/configuration:** `ext2fs_read_dir_block4`, `ext2fs_write_dir_block4` plus compatibility wrappers.
- **Dependencies:** IO channel read/write, `ext2fs_dir_block_csum_verify/set`, `ext2fs_dirent_swab_in/out`.
- **Integration role:** Boundary between raw block IO and logical dir parsing.
- **Risks:** Can report checksum invalid after successful read; big-endian temporary-buffer path adds copy/alloc failure surface.

## `sources/base-system/e2fsprogs/lib/ext2fs/dirhash.c`
- **Purpose:** Directory name hashing for htree indexing (legacy, half-MD4, TEA; signed/unsigned variants).
- **Important symbols/configuration:** `ext2fs_dirhash`, `ext2fs_dirhash2`; `dx_hack_hash`, `halfMD4Transform`, `TEA_transform`; hash-version constants.
- **Dependencies:** `ext2_fs.h` constants, optional NLS casefold ops through `ext2fs_nls_table`.
- **Integration role:** Produces hash/minor-hash keys used in indexed directories and casefold-aware hashing.
- **Risks:** No normalization unless `ext2fs_dirhash2` with charset/casefold is used; wrong hash version/flags breaks lookup compatibility.

## `sources/base-system/e2fsprogs/lib/ext2fs/dosio.c`
- **Purpose:** DOS BIOS-based IO manager backend for libext2fs.
- **Important symbols/configuration:** `dos_io_manager`; `dos_open/read_blk/write_blk`; CHS conversion `lba2chs`; partition scanning.
- **Dependencies:** DOS headers (`bios.h`, `io.h`), `dosio.h`, ext2 IO abstractions.
- **Integration role:** Legacy/non-POSIX platform adapter implementing `struct_io_manager`.
- **Risks:** Multiple legacy hazards: mutates `dev` input string, limited partition scanning (no extended partitions), CHS/read-size constraints, and suspicious `realloc` sizing logic for partition cache growth.

## `sources/base-system/e2fsprogs/lib/ext2fs/dosio.h`
- **Purpose:** Data structures/macros for DOS disk IO backend.
- **Important symbols/configuration:** `CHS`, `PARTITION`, `PTABLE_ENTRY`, BIOS opcodes, `_dio_error`/`_dio_hw_error`, hardware error macros.
- **Dependencies:** Turbo C / DJGPP conditional packing and model constraints.
- **Integration role:** Shared ABI between DOS backend source and consumers.
- **Risks:** Packed struct and DOS-compiler assumptions are platform-fragile; comments mention extended partition traversal not fully implemented in source.

## `sources/base-system/e2fsprogs/lib/ext2fs/dupfs.c`
- **Purpose:** Deep-copy/duplicate an `ext2_filsys` handle.
- **Important symbols/configuration:** `ext2fs_dup_handle`; duplicates superblocks, group descriptors, maps, badblocks, dblist, MMP buffers/fd.
- **Dependencies:** Memory helpers, bitmap copy APIs, io channel refcount bump, `dup()` for MMP fd.
- **Integration role:** Enables independent handles sharing underlying IO channel.
- **Risks:** Partial-copy error path relies on `ext2fs_free(fs)` correctness to avoid leaks; shared IO channel means some state remains coupled.

## `sources/base-system/e2fsprogs/lib/ext2fs/e2image.h`
- **Purpose:** Defines on-disk header format for e2image snapshots.
- **Important symbols/configuration:** `struct ext2_image_hdr` with magic fields, filesystem identity, offsets for super/inode/inodemap/blockmap regions.
- **Dependencies:** ext2 integer types (`__u32`, etc.).
- **Integration role:** Contract between e2image producer/consumer tools.
- **Risks:** Struct is layout-sensitive; any packing/alignment mismatch would break compatibility.

## `sources/base-system/e2fsprogs/lib/ext2fs/expanddir.c`
- **Purpose:** Grow a directory by allocating/appending a new data block (or expanding inline data path).
- **Important symbols/configuration:** `ext2fs_expand_dir`; iterator callback `expand_dir_proc`; goal block heuristics; inode size/block count updates.
- **Dependencies:** block allocator, block iterator append mode, dir block write helpers, inline-data expansion fallback.
- **Integration role:** Used when directory insertion needs additional space.
- **Risks:** Multi-step allocate/write/inode-update sequence can leave partial progress on failures; correctness depends on bitmap/accounting updates.

## `sources/base-system/e2fsprogs/lib/ext2fs/ext2_err.et.in`
- **Purpose:** Source table for generated libext2fs error codes/messages.
- **Important symbols/configuration:** `error_table ext2`; dense `EXT2_ET_*` catalog including checksum, inode/extent, MMP, inline-data, corruption errors.
- **Dependencies:** Processed by com_err tooling during build; version token `@E2FSPROGS_VERSION@`.
- **Integration role:** Central error taxonomy used across the library for stable diagnostics.
- **Risks:** Message/code drift impacts tooling/scripts that match exact errors; generated artifacts must stay in sync with headers/users.

## `sources/base-system/e2fsprogs/lib/ext2fs/ext2_ext_attr.h`
- **Purpose:** On-disk extended-attribute header/entry format and helper macros.
- **Important symbols/configuration:** `ext2_ext_attr_header`, `ext2_ext_attr_entry`; alignment macros (`EXT2_EXT_ATTR_LEN/NEXT/SIZE`); `EXT2_XATTR_SIZE_MAX`.
- **Dependencies:** ext2 integer types; optional kernel API declarations under `__KERNEL__`.
- **Integration role:** Shared definition used by EA parse/verify/checksum logic.
- **Risks:** Pointer arithmetic macros are easy to misuse; malformed on-disk lengths/offsets are a major corruption attack surface.

## `sources/base-system/e2fsprogs/lib/ext2fs/ext2_fs.h`
- **Purpose:** Primary ext2/3/4 on-disk format and feature-flag header for userspace library.
- **Important symbols/configuration:** superblock/group descriptor/inode/dirent structs; feature bits and inline accessors (`ext2fs_has_feature_*`); checksum-related fields/constants; htree and MMP structures.
- **Dependencies:** `ext2_types.h`; compiler feature macros; endian-aware typed aliases.
- **Integration role:** Foundational ABI contract for virtually all libext2fs operations.
- **Risks:** Extremely high compatibility sensitivity; endian/packing/bitfield mistakes cascade into widespread corruption or false feature detection.

## `sources/base-system/e2fsprogs/lib/ext2fs/ext2_io.h`
- **Purpose:** IO manager abstraction layer and channel interface.
- **Important symbols/configuration:** `struct_io_manager`, `struct_io_channel`, flags (`IO_FLAG_*`, `CHANNEL_FLAGS_*`), convenience macros, 32/64-bit block APIs, discard/zeroout/flock hooks.
- **Dependencies:** `ext2_types.h`; platform-specific default managers (`unix_io_manager`/`windows_io_manager`).
- **Integration role:** Decouples filesystem logic from backend transport (file, block device, sparse, undo, test, DOS).
- **Risks:** Backend capability mismatches (64-bit, flock, direct IO) can cause runtime failures; callback error handlers must be consistent.

## `sources/base-system/e2fsprogs/lib/ext2fs/ext2_types.h.in`
- **Purpose:** Configure-time template for fixed-width ext2 types and endian-tagged aliases.
- **Important symbols/configuration:** typedefs for `__u8/__u16/...`; `__leXX/__beXX` bitwise types; build placeholders (`@SIZEOF_*@`, `@ASM_TYPES_HEADER@`, `@PUBLIC_CONFIG_HEADER@`).
- **Dependencies:** Autoconf/configure substitution pipeline; `<stdint.h>`.
- **Integration role:** Base type layer consumed by all ext2fs headers/sources.
- **Risks:** Misconfigured size substitutions break ABI and on-disk parsing; template contains deliberate error stubs if no suitable integer width is found.

