# Research: sources/base-system/exfatprogs/include/upcase_table.h

Source group: `group-002022-bb18167cdd2e`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/base-system/exfatprogs/include/exfat_dir.h`
- **Purpose:** Directory-entry traversal and lookup API for exFAT directories, plus file dentry-set create/update helpers and cluster allocation entry points.
- **Important symbols/configuration:** `struct exfat_de_iter` (stateful iterator with read-ahead and offset tracking), `struct exfat_lookup_filter` (callback-driven matching and output location contract), `INVALID_NAME_NUM_MAX`, APIs like `exfat_lookup_file*`, `exfat_create_file`, checksum/name-hash functions.
- **Dependencies:** Forward-depends on `struct exfat`, `exfat_inode`, `exfat_dentry`, `buffer_desc`, `clus_t`, `__le16`, `off_t`, `bool` from other headers.
- **Integration role:** Core bridge between in-memory inode model and on-disk dentry layout; likely used by fsck/mkfs/tune-style operations when scanning/modifying directory contents.
- **Risks:** Iterator state machine complexity (advance/revert/dirty flush) can corrupt offsets or miss entries if misused; callback contract (`0/1/errno`) is easy to mishandle; name-hash bitmap lifetime/ownership is implicit.
- **Study notes:** Trace one full path: `lookup -> iterator get/advance -> out.dev_offset semantics -> add/update dentry set`; verify how `max_skip_dentries` and empty-slot selection rules are implemented.

### `sources/base-system/exfatprogs/include/exfat_fs.h`
- **Purpose:** In-memory filesystem model (`exfat`, `exfat_inode`), buffer descriptor, path-resolution context, and allocation/free helpers.
- **Important symbols/configuration:** `struct exfat_inode` (tree/list links + dentry metadata), `struct exfat` (boot sector, bitmaps, upcase table, root, lookup buffer), `NAME_BUFFER_SIZE`, `path_resolve_ctx`, `exfat_get_read_size()` clamped to `MIN(clus_size, 4*KB)`.
- **Dependencies:** Includes `list.h`; requires types/macros from `libexfat.h` and on-disk structs (`pbr`, `clus_t`, `__le16`, `PATH_MAX`, `MB_LEN_MAX`, `EXFAT_BITMAP_SIZE`).
- **Integration role:** Shared state container used across directory, FAT, label/guid, and path logic; central ownership/lifetime boundary.
- **Risks:** Flexible array `name[0]` is legacy style and easy to size incorrectly; multiple bitmap pointers require strict ownership discipline; `lookup_buffer` shared usage may not be thread-safe.
- **Study notes:** Map allocation/free pairs (`alloc_exfat/free_exfat`, inode + child list teardown) and confirm who owns `dentry_set` memory on inode lifecycle.

### `sources/base-system/exfatprogs/include/exfat_ondisk.h`
- **Purpose:** Canonical exFAT on-disk constants and packed structures (PBR, BPB/BSX, directory entry union).
- **Important symbols/configuration:** endianness conversion macros, dentry type constants (`EXFAT_FILE`, `EXFAT_STREAM`, `EXFAT_NAME`, etc.), attribute flags, cluster sentinels, packed `struct exfat_dentry` with accessor macros (`file_attr`, `stream_start_clu`, ...).
- **Dependencies:** `<stdint.h>`, `<byteswap.h>`, `<linux/fs.h>`, optional `config.h`; relies on kernel-style integer typedefs.
- **Integration role:** ABI contract layer between raw sectors and all higher-level parsing/writing code.
- **Risks:** Packed unions + macro field aliases can hide alignment/strict-aliasing issues; wrong endianness macro usage will silently corrupt metadata; type constants must match spec exactly.
- **Study notes:** Validate every writer path updates both primary entry and related extension entries plus checksums per this layout.

### `sources/base-system/exfatprogs/include/libexfat.h`
- **Purpose:** Primary public utility header: shared types/macros, bitmap helpers, block-device/user-input structs, and broad API surface for I/O, UTF conversion, FAT traversal, label/guid, and logging.
- **Important symbols/configuration:** `clus_t`, size/rounding macros, volume/cluster limits, bitmap operations (`BITMAP_*`, `exfat_bitmap_*`), `struct exfat_blk_dev`, `struct exfat_user_input`, print-level macros.
- **Dependencies:** stdlib/system headers plus exFAT constants/types from other headers (`VOLUME_LABEL_MAX_LEN`, `EXFAT_FIRST_CLUSTER`, `struct pbr`, `struct exfat_dentry`).
- **Integration role:** Cross-module foundation used by tools and library code for device access, metadata operations, and diagnostics.
- **Risks:** Header guard appears incomplete (`#ifndef _LIBEXFAT_H` without visible `#define`) so multiple-include protection may fail; macro-heavy API can evaluate arguments multiple times; logging macros depend on global `print_level`.
- **Study notes:** Check include order across project to ensure required constants are available; audit callers for bitmap index assumptions (`c >= EXFAT_FIRST_CLUSTER`).

### `sources/base-system/exfatprogs/include/list.h`
- **Purpose:** Linux-kernel-style intrusive doubly linked-list primitives/macros.
- **Important symbols/configuration:** `list_head`, `container_of`, insertion/deletion/move/splice helpers, iteration macros (`list_for_each_entry_safe`, etc.), poison pointers.
- **Dependencies:** Assumes GNU extensions (`typeof`, statement expressions); depends on `size_t`/`offsetof`.
- **Integration role:** Backbone for inode tree/list management in `exfat_fs.h` and likely other internal object registries.
- **Risks:** Unsafe if entries are uninitialized or reused after `list_del`; `list_for_each_prev` uses `prefetch()` but this header does not define it, so build relies on external definition or permissive compiler setup.
- **Study notes:** Prefer `_safe` iteration macros for mutation loops; verify all list nodes are `INIT_LIST_HEAD`-initialized at allocation time.

### `sources/base-system/exfatprogs/include/upcase_table.h`
- **Purpose:** Embedded default exFAT upcase mapping table used for case-insensitive Unicode name handling.
- **Important symbols/configuration:** `default_upcase_table[EXFAT_UPCASE_TABLE_SIZE]` static byte array.
- **Dependencies:** Needs `EXFAT_UPCASE_TABLE_SIZE` from `libexfat.h`.
- **Integration role:** Fallback/source data for name hash/comparison when filesystem upcase table is absent or for initialization.
- **Risks:** Very large header constant increases compile-time and object size per translation unit (`static` gives internal copies); header guard appears incomplete (`#ifndef _UPCASE_TABLE_H` without visible `#define`).
- **Study notes:** Confirm runtime path: when on-disk upcase exists vs when this default table is used; check checksum/size validation against spec.

### `sources/base-system/exfatprogs/include/utils.h`
- **Purpose:** Small utility interface for progress-bar state and update routines.
- **Important symbols/configuration:** `struct progress_bar` with dual representation (`float unit` under `PROG_CALC_FLOAT`, else `uint64_t total`), `progress_init`, `progress_update`.
- **Dependencies:** `<stdint.h>` plus compile-time macro `PROG_CALC_FLOAT`.
- **Integration role:** Shared UX/status reporting helper likely used by long-running operations (format/check/repair).
- **Risks:** 32-bit `start/stop/current` may overflow for very large workloads; behavior differs by compile flag, affecting precision and deterministic output.
- **Study notes:** Inspect implementation for clamping/divide-by-zero when `start == stop` and for terminal output throttling by `resolution`.

### `sources/base-system/exfatprogs/include/version.h`
- **Purpose:** Single-source version constant for exfatprogs.
- **Important symbols/configuration:** `EXFAT_PROGS_VERSION "1.3.2"`.
- **Dependencies:** None beyond preprocessor.
- **Integration role:** Used by `--version`/about output and potentially build/package metadata consistency checks.
- **Risks:** Header guard appears incomplete (`#ifndef _VERSION_H` without visible `#define`), so multiple inclusion can re-define macro in atypical include flows.
- **Study notes:** Verify release automation updates this value and syncs with packaging/changelog tags.

