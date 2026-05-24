# Research: sources/base-system/libarchive/libarchive/archive_read_disk_set_standard_lookup.c

Source group: `group-003627-91deec16ad4f`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE: `sources/base-system/libarchive/libarchive/archive_read.c`
- **Purpose**: Core read-side engine for stream archives: object lifecycle (`archive_read_new/free/close`), client callback plumbing, filter/format bidding, header iteration, data read/skip/seek, and internal read-ahead/consume buffer machinery.
- **Important symbols/config**: `archive_read_vtable`; `archive_read_open1`; `choose_filters` (bounded by `MAX_NUMBER_FILTERS`=25); `choose_format`; `__archive_read_ahead` / `__archive_read_filter_ahead`; `__archive_read_filter_consume`; `__archive_read_filter_seek`; multi-volume helpers (`archive_read_set_callback_data2`, `client_switch_proxy`).
- **Dependencies**: `archive_private.h`, `archive_read_private.h`, `archive_entry.h`; uses registered format/filter vtables supplied by other libarchive units; relies on client callbacks for open/read/skip/seek/close/switch.
- **Integration role**: Central dispatcher between user-facing API and per-format/per-filter implementations; almost all read paths pass through this file’s state machine and buffer semantics.
- **Risks**: Complex state transitions (`NEW/HEADER/DATA/EOF/FATAL/CLOSED`) are regression-prone; filter/format bidding errors can hard-fail early; sparse handling in `archive_read_data` can return `ARCHIVE_RETRY` on out-of-order blocks; multi-node seek/switch logic is subtle.
- **Study notes**: Trace one full flow: `archive_read_new` → support registrations → `archive_read_open1` → `choose_filters/format` → `archive_read_next_header2` → `archive_read_data_block`/`archive_read_data`; separately map how `client_skip_proxy` vs `client_seek_proxy` decisions affect performance and correctness.

### FILE: `sources/base-system/libarchive/libarchive/archive_read_add_passphrase.3`
- **Purpose**: Manpage for encrypted-read passphrase APIs.
- **Important symbols/config**: `archive_read_add_passphrase`, `archive_read_set_passphrase_callback`; documents empty/NULL passphrase behavior (`ARCHIVE_FAILED`) and callback fallback behavior.
- **Dependencies**: Public `archive.h` API docs; paired implementation in `archive_read_add_passphrase.c`.
- **Integration role**: User contract for supplying static passphrase lists plus dynamic callback retrieval.
- **Risks**: Documentation is brief and does not detail rotation/caching internals; callers may assume callback is always first, but docs specify it is fallback after registered passphrases.
- **Study notes**: Compare doc behavior against implementation candidate rotation and callback insertion semantics.

### FILE: `sources/base-system/libarchive/libarchive/archive_read_add_passphrase.c`
- **Purpose**: Implements passphrase list management and callback-based passphrase retrieval for encrypted archives.
- **Important symbols/config**: linked-list helpers (`add_passphrase_to_tail`, `remove_passphrases_from_head`, `insert_passphrase_to_head`); `archive_read_add_passphrase`; `archive_read_set_passphrase_callback`; internal iterator/reset (`__archive_read_reset_passphrase`, `__archive_read_next_passphrase`).
- **Dependencies**: `archive_read_private.h` for `struct archive_read` passphrase fields; memory/error handling via `archive_set_error`.
- **Integration role**: Called by format readers when decrypting entries; supplies next candidate and persists callback-provided passphrases into list for reuse.
- **Risks**: Candidate counter logic is nontrivial and easy to misuse if reset is forgotten; passphrase lifetime/security depends on later cleanup (zeroization happens in `archive_read.c` free path).
- **Study notes**: Verify call sites always invoke `__archive_read_reset_passphrase` per-entry before retries; inspect formats’ retry loops for alignment with `candidate` semantics.

### FILE: `sources/base-system/libarchive/libarchive/archive_read_append_filter.c`
- **Purpose**: Allows explicit filter chain construction (append known filter codes or external program filter) instead of pure auto-bidding.
- **Important symbols/config**: `archive_read_append_filter`; `archive_read_append_filter_program(_signature)`; sets `a->bypass_filter_bidding = 1`; maps `ARCHIVE_FILTER_*` codes to `archive_read_support_filter_*`.
- **Dependencies**: filter support registration functions from other files; `archive_read_private.h` bidder/filter structs.
- **Integration role**: Opt-in override path that prebuilds decompression pipeline before `archive_read_open1`.
- **Risks**: Internal bidder lookup by name/program assumptions is fragile; on init failure it frees filter chain and returns fatal, so misuse can wipe previously built pipeline.
- **Study notes**: Check interaction with `archive_read_open1` branch that appends terminal `NONE` filter when bypassing bidding.

### FILE: `sources/base-system/libarchive/libarchive/archive_read_data.3`
- **Purpose**: Manpage for entry data read APIs.
- **Important symbols/config**: `archive_read_data`, `archive_read_data_block`, `archive_read_data_skip`, `archive_read_data_into_fd`; return code contract (`OK/WARN/EOF/RETRY/FATAL`), sparse-file semantics of block API.
- **Dependencies**: Public API docs linked to `archive_read_*` family.
- **Integration role**: Defines expected behavior for convenience-copy API vs zero-copy sparse-aware API.
- **Risks**: Caller misuse risk: mixing `archive_read_data` and `archive_read_data_block` on same entry is discouraged in implementation docs and can corrupt expectations.
- **Study notes**: Pair with `archive_read.c` implementation details for gaps/zero-fill and skip-on-next-header behavior.

### FILE: `sources/base-system/libarchive/libarchive/archive_read_data_into_fd.c`
- **Purpose**: Convenience routine to stream current entry data into an fd, sparse-aware and minimizing copies.
- **Important symbols/config**: `archive_read_data_into_fd`; `pad_to`; `MAX_WRITE`=1MiB chunk cap; lseek-based hole creation for regular files, zero-write fallback for non-seekable outputs.
- **Dependencies**: `archive_read_data_block` producer; POSIX `fstat/lseek/write`.
- **Integration role**: High-level sink utility built on block API; used by callers that want direct extraction-like write without manual loops.
- **Risks**: Write/seek errors become fatal; behavior differs by target fd type (regular file vs pipe/socket); assumes archive offsets are monotonic and trustworthy.
- **Study notes**: Compare with extraction path logic to understand where metadata/permissions are intentionally out of scope here.

### FILE: `sources/base-system/libarchive/libarchive/archive_read_disk.3`
- **Purpose**: Manpage for disk-reader API (`archive_read_disk_*`) that emits `archive_entry` metadata from filesystem traversal.
- **Important symbols/config**: behavior flags (`ARCHIVE_READDISK_*`), symlink modes (`logical/physical/hybrid`), lookup hooks, matching/metadata-filter callbacks, filesystem classification helpers.
- **Dependencies**: Corresponds to implementation in `archive_read_disk_posix.c`, `archive_read_disk_entry_from_file.c`, and lookup helper file.
- **Integration role**: Public contract for “read from filesystem” mode (as opposed to reading archive streams).
- **Risks**: Some features are platform-dependent (ACL/xattr/sparse, atime restore); docs note hybrid mode currently logical-like and include known API limitations.
- **Study notes**: Track which documented behaviors are conditional at compile-time by platform macros in implementation.

### FILE: `sources/base-system/libarchive/libarchive/archive_read_disk_entry_from_file.c`
- **Purpose**: Populate an `archive_entry` from an on-disk object: stat info, uid/gid names, flags, symlink target, ACL/xattr/Mac metadata, sparse map.
- **Important symbols/config**: `archive_read_disk_entry_from_file`; helper `archive_read_disk_entry_setup_path`; feature modules `setup_xattrs`, `setup_mac_metadata`, `setup_sparse` (`SEEK_HOLE/SEEK_DATA` or Linux FIEMAP fallback).
- **Dependencies**: `archive_read_disk_private.h`; heavy OS syscalls/macros (`ioctl`, xattr APIs, `copyfile`, `readlinkat`, `FS_IOC_FIEMAP`, etc.).
- **Integration role**: Metadata enrichment backend used by traversal code (`archive_read_disk_posix.c`) and direct entry-from-file API callers.
- **Risks**: Extensive platform branches and syscall variability; opens extra fds opportunistically; partial failures often degrade to `ARCHIVE_WARN` (not fatal), so callers must inspect warnings.
- **Study notes**: Understand precedence of data sources (`stat` arg vs fd vs path) and when symlink-follow mode changes behavior for xattr/stat calls.

### FILE: `sources/base-system/libarchive/libarchive/archive_read_disk_posix.c`
- **Purpose**: POSIX directory traversal and disk-read engine implementing `archive_read_disk_*` runtime behavior and vtable.
- **Important symbols/config**: internal `struct tree`/`tree_entry` stack walker, visit states (`TREE_REGULAR/POSTDESCENT/POSTASCENT`), symlink mode handling (`L/P/H`), mount/filesystem tracking, sparse data block reader, atime restoration logic.
- **Dependencies**: `archive_read_disk_private.h`, `archive_entry.h`, POSIX dir/stat/fd APIs; platform-specific filesystem probes (`statfs/statvfs`, Linux magic constants, `openat` paths).
- **Integration role**: Primary execution path for `archive_read_disk_new/open/next_header/data_block/descend`; orchestrates traversal, filtering/matching callbacks, metadata capture, and content reads.
- **Risks**: Stateful traversal with fd/chdir juggling is delicate; error recovery differentiates recoverable dir errors vs fatal traversal failure; symbolic-link cycle/loop handling is noted as TODO.
- **Study notes**: Follow `next_entry` + `tree_next` interaction first; then inspect `archive_read_disk_descend` for how traversal breadth/depth is caller-controlled.

### FILE: `sources/base-system/libarchive/libarchive/archive_read_disk_private.h`
- **Purpose**: Internal struct/API declarations for disk-read implementation.
- **Important symbols/config**: `struct archive_read_disk` fields for symlink behavior, tree hooks, behavior flags, uname/gname lookup hooks, matching callbacks, metadata filter callback; helper declarations for entry path/ACL setup.
- **Dependencies**: Internal-only (`__LIBARCHIVE_BUILD` guard), includes ACL platform header.
- **Integration role**: Shared contract between disk-read source files; enables modular implementations (`*_posix.c`, `*_entry_from_file.c`, ACL modules).
- **Risks**: ABI-like coupling across internal C files; function pointer fields increase flexibility but add misuse surface if not initialized consistently.
- **Study notes**: Use this header as map of configurable behaviors when reading implementation call chains.

### FILE: `sources/base-system/libarchive/libarchive/archive_read_disk_set_standard_lookup.c`
- **Purpose**: Optional uid/gid→name lookup implementation with small cache using `getpwuid(_r)` / `getgrgid(_r)`.
- **Important symbols/config**: `archive_read_disk_set_standard_lookup`; `struct name_cache` (`name_cache_size`=127); negative cache sentinel `NO_NAME`; cleanup handler.
- **Dependencies**: POSIX passwd/group APIs; integrates via `archive_read_disk_set_{gname,uname}_lookup`.
- **Integration role**: Pluggable enhancement over default trivial lookup, trading code size/runtime dependencies for richer metadata names.
- **Risks**: Pulls in heavy libc/NSS path; cache is direct-mapped and collision-prone; on lookup errors it sets archive error but returns NULL names (callers must tolerate missing names).
- **Study notes**: Examine reentrant vs non-reentrant branches and buffer growth-on-`ERANGE`; useful for understanding why this module is split out for size-sensitive builds.

