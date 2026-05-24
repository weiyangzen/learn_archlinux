# Folder Research: sources/base-system/btrfs-progs/common

This folder-level research note was generated from completed per-file research artifacts.

## Coverage

- Direct files: 60
- Recursive files: 60
- Direct child folders: 0

## Direct Child Folders

- None

## Direct File Signals

### `sources/base-system/btrfs-progs/common/array.c`

- Status: `OK`
- - Purpose: Implements a small extensible array of `void *` with fixed growth increments (`alloc_increment=32`) for generic pointer storage.
- - Important symbols/config: `struct array` lifecycle via `array_init`, `array_append`, `array_free`, `array_free_elements`, `array_clear`, `array_use_capacity`; append does `realloc` + zero-init of new slots.

### `sources/base-system/btrfs-progs/common/array.h`

- Status: `OK`
- - Purpose: Public interface for the generic pointer array utility.
- - Important symbols/config: `struct array { void **data; unsigned int length; unsigned int capacity; }` and API declarations for init/free/append/clear operations.

### `sources/base-system/btrfs-progs/common/box.h`

- Status: `OK`
- - Purpose: Macro layer supporting “single binary / many tools” mode where command entrypoints are switched by executable name.
- - Important symbols/config: `ENABLE_BOX` gate; `BOX_MAIN(name)` maps to `name##_main` when boxed, otherwise `main`; `DECLARE_BOX_MAIN` declarations for built-in tools (`mkfs`, `image`, `convert`, `btrfstune`, `find_ro...

### `sources/base-system/btrfs-progs/common/clear-cache.c`

- Status: `OK`
- - Purpose: Implements free-space cache/tree validation, cleanup, repair helpers, and inode-cache cleanup for btrfs check/maintenance workflows.
- - Important symbols/config: `btrfs_clear_v1_cache`, `do_clear_free_space_cache`, `validate_free_space_cache`, `truncate_free_ino_items`, `clear_ino_cache_items`; repair helpers like `remove_free_space_entries`; transa...

### `sources/base-system/btrfs-progs/common/clear-cache.h`

- Status: `OK`
- - Purpose: Declares public free-space and inode-cache cleanup/validation entry points.
- - Important symbols/config: APIs: `btrfs_clear_v1_cache`, `do_clear_free_space_cache`, `validate_free_space_cache`, `truncate_free_ino_items`, `clear_ino_cache_items`, `has_running_replace_or_balance`.

### `sources/base-system/btrfs-progs/common/compat.c`

- Status: `OK`
- - Purpose: Android-specific compatibility shims for missing pthread cancellation and GNU `qsort_r` behavior.
- - Important symbols/config: Under `__ANDROID__`, defines `pthread_setcanceltype`, `pthread_setcancelstate`, `pthread_cancel` via `SIGUSR1`; sets signal handler with `btrfs_set_thread_exit_handler`; implements context-...

### `sources/base-system/btrfs-progs/common/compat.h`

- Status: `OK`
- - Purpose: Provides Android-only API surface for missing pthread and `qsort_r` interfaces.
- - Important symbols/config: Defines cancel-related pthread constants, declares replacement pthread APIs and `qsort_r`; guarded entirely by `#ifdef __ANDROID__`.

### `sources/base-system/btrfs-progs/common/cpu-utils.c`

- Status: `OK`
- - Purpose: Runtime detection and reporting of x86_64 CPU feature flags used by optimized code paths.
- - Important symbols/config: Globals `__cpu_flags`, `__cpu_flags_orig`; detection in `cpu_detect_flags` via `__builtin_cpu_supports` and manual CPUID leaf 7 for SHA; controls via `cpu_set_level`, `cpu_reset_level`, dis...

### `sources/base-system/btrfs-progs/common/cpu-utils.h`

- Status: `OK`
- - Purpose: Public enum/API for CPU capability discovery and feature checks.
- - Important symbols/config: `enum cpu_feature` bit definitions (`SSE2`, `SSSE3`, `SSE41`, `SSE42`, `PCLMUL`, `SHA`, `AVX`, `AVX2`), globals for current/original flags, inline `cpu_has_feature`.

### `sources/base-system/btrfs-progs/common/defs.h`

- Status: `OK`
- - Purpose: Tiny shared constants header.
- - Important symbols/config: `BTRFS_UUID_UNPARSED_SIZE` set to `37` (36 chars + NUL).

### `sources/base-system/btrfs-progs/common/device-scan.c`

- Status: `OK`
- - Purpose: Device discovery/registration helpers for btrfs filesystems, including fsid tracking and multipath filtering.
- - Important symbols/config: `check_arg_type`, `test_uuid_unique`, `btrfs_scan_devices`, `btrfs_scan_argv_devices`, `btrfs_register_one_device`, `btrfs_add_to_fsid`, `is_seen_fsid` hash set (`SEEN_FSID_HASH_SIZE`), `bt...

### `sources/base-system/btrfs-progs/common/device-scan.h`

- Status: `OK`
- - Purpose: Interface for device scan/register operations and fsid de-dup tracking.
- - Important symbols/config: argument-type enum (`BTRFS_ARG_*`), scan flags, `struct seen_fsid`, APIs for scan, registration, fsid hash management, and UUID uniqueness checks.

### `sources/base-system/btrfs-progs/common/device-utils.c`

- Status: `OK`
- - Purpose: Generic and btrfs-specific block device operations: discard/zeroing, sizing, queue metadata, zoned preparation, aligned direct IO wrappers.
- - Important symbols/config: `btrfs_prepare_device` with `PREP_DEVICE_*` flags, `device_discard_blocks`, `device_zero_blocks`, `btrfs_wipe_existing_sb`, `device_get_partition_size*`, `device_get_zone_*`, `btrfs_direct_...

### `sources/base-system/btrfs-progs/common/device-utils.h`

- Status: `OK`
- - Purpose: Public helpers for block-device preparation, querying, and aligned IO.
- - Important symbols/config: `PREP_DEVICE_*` option bits, `DEVICE_ZONE_UNUSABLE_UNKNOWN`, wrappers `btrfs_pread/pwrite` selecting direct IO conditionally under `BTRFS_ZONED`.

### `sources/base-system/btrfs-progs/common/extent-cache.c`

- Status: `OK`
- - Purpose: Red-black-tree backed extent interval cache with optional objectid dimension and range-merge insertion.
- - Important symbols/config: `cache_tree_init`, `add_cache_extent`, `lookup/search_cache_extent[2]`, `insert_cache_extent[2]`, `add_merge_cache_extent`, traversal helpers (`first/next/prev/last`), free helpers.

### `sources/base-system/btrfs-progs/common/extent-cache.h`

- Status: `OK`
- - Purpose: Type and API definitions for extent cache trees.
- - Important symbols/config: `struct cache_tree`, `struct cache_extent` (`objectid,start,size`), APIs for lookup/search/insert/remove/free, macro generators for type-specific free wrappers.

### `sources/base-system/btrfs-progs/common/extent-tree-utils.c`

- Status: `OK`
- - Purpose: Small traversal utility to locate next data/metadata extent item while scanning extent tree.
- - Important symbols/config: `btrfs_next_extent_item` loops with `btrfs_next_item` until key type is `BTRFS_EXTENT_ITEM_KEY` or `BTRFS_METADATA_ITEM_KEY`, with `max_objectid` cap.

### `sources/base-system/btrfs-progs/common/extent-tree-utils.h`

- Status: `OK`
- - Purpose: Declaration of extent-tree iteration helper.
- - Important symbols/config: `btrfs_next_extent_item(struct btrfs_root*, struct btrfs_path*, u64 max_objectid)`.

### `sources/base-system/btrfs-progs/common/filesystem-utils.c`

- Status: `OK`
- - Purpose: Filesystem-level helpers for rootid lookup and label get/set on mounted and unmounted filesystems.
- - Important symbols/config: `lookup_path_rootid`, `get_label[_mounted|_unmounted]`, `set_label[_mounted|_unmounted]`, `check_label` length guard against `BTRFS_LABEL_SIZE`.

### `sources/base-system/btrfs-progs/common/filesystem-utils.h`

- Status: `OK`
- - Purpose: Public declarations for filesystem rootid/label operations.
- - Important symbols/config: `lookup_path_rootid`, `get_label`, `set_label`, and mounted/unmounted label helper APIs.

### `sources/base-system/btrfs-progs/common/format-output.c`

- Status: `OK`
- - Purpose: Unified text/JSON output formatter driven by row specifications and nested group state.
- - Important symbols/config: `fmt_start/end`, `fmt_print`, group/list helpers, `rowspec` format dispatch (`%printf`, `bool`, `str`, `uuid`, `date-time`, `duration`, `size`, etc.), JSON nesting limit enforcement (`JSON_...

### `sources/base-system/btrfs-progs/common/format-output.h`

- Status: `OK`
- - Purpose: Defines output schema descriptors and formatter context API.
- - Important symbols/config: `struct rowspec` key/fmt mappings, `enum json_type`, `struct format_ctx` state arrays, helper prototypes for start/end/print and group boundaries.

### `sources/base-system/btrfs-progs/common/fsfeatures.c`

- Status: `OK`
- - Purpose: Feature policy engine for mkfs/runtime feature parsing, listing, validation, and kernel compatibility checks.
- - Important symbols/config: feature tables (`mkfs_features`, `runtime_features`) with compat/safe/default versions, parsers (`btrfs_parse_*_features`), stringification, `btrfs_check_sectorsize`, `btrfs_check_nodesize`...

### `sources/base-system/btrfs-progs/common/fsfeatures.h`

- Status: `OK`
- - Purpose: Public feature flags/state structures and feature utility APIs.
- - Important symbols/config: `struct btrfs_mkfs_features`, runtime feature bits, default and convert-allowed feature presets, `BTRFS_FEATURE_STRING_BUF_SIZE`, sectorsize/nodesize/kernel version check APIs.

### `sources/base-system/btrfs-progs/common/help.c`

- Status: `OK`
- - Purpose: CLI usage/help rendering, argument-count validation, and generic no-option argument cleaning.
- - Important symbols/config: `usage*` family, `clean_args_no_options[_relaxed]`, `usage_unknown_option`, `help_unknown_token`, `help_ambiguous_token`, `output_formats` table, `argv0_buf` mutators.

### `sources/base-system/btrfs-progs/common/help.h`

- Status: `OK`
- - Purpose: Declarations and formatting macros for CLI help/usage framework.
- - Important symbols/config: getopt value constants (`GETOPT_VAL_*`), help layout constants, `OPTLINE`/`HELPINFO_*` insertion macros, `format_desc`, function prototypes for usage/help/check helpers.

### `sources/base-system/btrfs-progs/common/inject-error.c`

- Status: `OK`
- - Purpose: Optional test-time error injection framework controlled by build flag and environment variable.
- - Important symbols/config: Under `INJECT`, `inject_error(cookie)` -> `__inject_error`; activation by `INJECT=<cookie>` env; `cookie==0` always injects for smoke testing.

### `sources/base-system/btrfs-progs/common/inject-error.h`

- Status: `OK`
- - Purpose: Compile-time interface for error injection macro.
- - Important symbols/config: `inject_error(cookie)` expands to runtime hook only when `INJECT` defined; otherwise constant false.

### `sources/base-system/btrfs-progs/common/internal.h`

- Status: `OK`
- - Purpose: Local kernel-style safe min/max/clamp macro suite with compile-time checks and single-evaluation behavior.
- - Important symbols/config: `min`, `max`, `clamp`, typed variants `min_t`, `max_t`, helper macros for constexpr/type checks and unique temp naming.

### `sources/base-system/btrfs-progs/common/messages.c`

- Status: `OK`
- - Purpose: Runtime message emission backend with verbosity filtering, common error string helpers, and `%pV` compatibility handling.
- - Important symbols/config: `pr_verbose`, `pr_stderr`, `error_msg`, `__btrfs_printf`, `btrfs_no_printk`, verbosity gate `should_print` based on global `bconf.verbose`.

### `sources/base-system/btrfs-progs/common/messages.h`

- Status: `OK`
- - Purpose: Logging/assertion macro framework with debug/trace toggles and common error abstractions.
- - Important symbols/config: prefixes, `error`/`warning`/`internal_error` macros, `UASSERT` (with optional backtrace), verbosity levels `LOG_*`, `%pV` compatibility macros (`DECLARE_PV`, `PV_FMT`, etc.), `enum common_e...

### `sources/base-system/btrfs-progs/common/open-utils.c`

- Status: `OK`
- - Purpose: Mount/device-aware opening and mounted-state detection helpers.
- - Important symbols/config: `check_mounted_where`, `check_mounted`, `get_btrfs_mount`, `btrfs_open_path`, `btrfs_open_file_or_dir`, `btrfs_open_dir`, `btrfs_open_mnt`; loop-device match helper `blk_file_in_dev_list`.

### `sources/base-system/btrfs-progs/common/open-utils.h`

- Status: `OK`
- - Purpose: Public API for mount checks and path/device opening helpers.
- - Important symbols/config: prototypes for mounted-state lookup and btrfs-aware open wrappers.

### `sources/base-system/btrfs-progs/common/parse-utils.c`

- Status: `OK`
- - Purpose: Parsing/conversion utility hub for numeric ranges, sized values, checksums/compression/profile/qgroup/tree identifiers.
- - Important symbols/config: `parse_u64`, `parse_u64_with_suffix`, `parse_range_*`, `parse_bg_profile`, `parse_qgroupid[_or_path]`, `parse_tree_id`, `parse_csum_type`, `parse_compress_type`, `fls64`.

### `sources/base-system/btrfs-progs/common/parse-utils.h`

- Status: `OK`
- - Purpose: Declarations for shared argument parsing helpers.
- - Important symbols/config: numeric, range, profile, qgroup, tree-id, checksum/compression parser prototypes plus `fls64`.

### `sources/base-system/btrfs-progs/common/path-utils.c`

- Status: `OK`
- - Purpose: Filesystem-path and device-path helpers including block/mount tests, loop-device backing resolution, canonicalization, and path concatenation utilities.
- - Important symbols/config: `path_is_block_device`, `path_is_a_mount_point`, `is_same_loop_file`, `path_canonicalize[_dm_name]`, `path_is_reg_or_block_device`, `path_is_in_dir`, `arg_copy_path`, `path_cat_out`, `path_...

### `sources/base-system/btrfs-progs/common/path-utils.h`

- Status: `OK`
- - Purpose: Public path/device helper declarations.
- - Important symbols/config: canonicalization, path concatenation/copy, type checks, loop comparison, containment check, basename/dirname wrappers, subvolume name validator.

### `sources/base-system/btrfs-progs/common/rbtree-utils.c`

- Status: `OK`
- - Purpose: Generic rb-tree insert/search/free wrappers with comparator callbacks.
- - Important symbols/config: `rb_insert` (returns `-EEXIST` on compare-equal), `rb_search` (optional `next_ret` fallback), `rb_free_nodes`.

### `sources/base-system/btrfs-progs/common/rbtree-utils.h`

- Status: `OK`
- - Purpose: Declares generic rb-tree callback types and helper APIs.
- - Important symbols/config: `rb_compare_nodes`, `rb_compare_keys`, `rb_free_node`, `FREE_RB_BASED_TREE` helper macro.

### `sources/base-system/btrfs-progs/common/root-tree-utils.c`

- Status: `OK`
- - Purpose: Root/subvolume tree construction and linkage helpers plus UUID-tree rebuild logic.
- - Important symbols/config: `btrfs_make_root_dir`, `btrfs_make_subvolume`, `btrfs_link_subvolume`, `btrfs_rebuild_uuid_tree`; internal rescanners `rescan_subvol_uuid`, `rescan_uuid_tree`.

### `sources/base-system/btrfs-progs/common/root-tree-utils.h`

- Status: `OK`
- - Purpose: Declares helper APIs for root dir setup, subvolume creation/linking, and UUID tree rebuild.
- - Important symbols/config: public prototypes for four high-level operations.

### `sources/base-system/btrfs-progs/common/send-stream.c`

- Status: `OK`
- - Purpose: Decoder/dispatcher for btrfs send streams; validates headers/CRC/TLVs and invokes operation callbacks.
- - Important symbols/config: `btrfs_read_and_process_send_stream`, command parser `read_cmd`, TLV extraction macros (`TLV_GET_*`), callback dispatch switch over `BTRFS_SEND_C_*`, stream version handling (supports <= `B...

### `sources/base-system/btrfs-progs/common/send-stream.h`

- Status: `OK`
- - Purpose: Defines callback interface (`struct btrfs_send_ops`) for all decoded send commands and exposes stream-processing entrypoint.
- - Important symbols/config: callbacks for subvol/snapshot creation, inode ops, writes/clones/xattrs, encoded writes, fallocate/fileattr/verity, and final processor function.

### `sources/base-system/btrfs-progs/common/send-utils.c`

- Status: `OK`
- - Purpose: Subvolume identity/path resolution helpers for send workflows.
- - Important symbols/config: `subvol_uuid_search`, `btrfs_subvolid_resolve` (recursive parent backref traversal), root-item readers `btrfs_read_root_item[_raw]`, search modes (`by root id/uuid/received uuid/path`).

### `sources/base-system/btrfs-progs/common/send-utils.h`

- Status: `OK`
- - Purpose: Declares subvolume search metadata type and lookup/path-resolution APIs.
- - Important symbols/config: `enum subvol_search_type`, `struct subvol_info` (uuids + transids + path), `subvol_uuid_search`, `btrfs_subvolid_resolve`.

### `sources/base-system/btrfs-progs/common/sort-utils.c`

- Status: `OK`
- - Purpose: Multi-key comparator composition framework for qsort-style sorting with optional descending flags.
- - Important symbols/config: `compare_init`, `compare_add_sort_key`, `compare_add_sort_id`, `compare_cmp_multi`, key parser `compare_parse_key_to_id`, lookup helpers (`compare_key_id`, `compare_id_name`, `compare_has_i...

### `sources/base-system/btrfs-progs/common/sort-utils.h`

- Status: `OK`
- - Purpose: Type definitions and API for comparator composition and sort-key metadata.
- - Important symbols/config: `struct sortdef {name,desc,comp,id}`, `struct compare` state (`comp[]`, `invert_map`, `count`), function pointer typedefs for plain and re-entrant comparators, `SORT_MAX_KEYS`.

### `sources/base-system/btrfs-progs/common/string-table.c`

- Status: `OK`
- - Purpose: Lightweight dynamic string table for aligned textual reporting.
- - Important symbols/config: `table_create`, `table_printf/table_vprintf`, `table_dump_range`, `table_clear_range`, `table_free`; formatting controls via first-character markers (`<`, `>`, `=`, `*C`) and spacing mode.

### `sources/base-system/btrfs-progs/common/string-table.h`

- Status: `OK`
- - Purpose: Declares string-table data model and APIs for formatted table output/cleanup.
- - Important symbols/config: `struct string_table` (cols/rows/header rows/spacing/flexible cells), spacing enum, dump/clear convenience inlines for header/body.

### `sources/base-system/btrfs-progs/common/string-utils.c`

- Status: `OK`
- Implements small string and CLI numeric parsing helpers used across `btrfs-progs` command code. The file mixes pure utility functions and argument parsers that intentionally terminate on invalid input.
- - `string_is_numerical(const char *str)`: strict ASCII digit-only check.

### `sources/base-system/btrfs-progs/common/string-utils.h`

- Status: `OK`
- Declares shared string and argument-conversion helpers for `btrfs-progs` common code.
- - Declarations for `string_is_numerical`, `string_has_prefix`, `strncpy_null`, and escape printing helpers.

### `sources/base-system/btrfs-progs/common/sysfs-utils.c`

- Status: `OK`
- Provides low-level helpers to open/read/write Btrfs sysfs nodes globally (`/sys/fs/btrfs/...`) and per-filesystem (`/sys/fs/btrfs/<fsid>/...`).
- - `sysfs_open_fsid_file_flags`, `sysfs_open_file_flags`: core path-building + `open` wrappers returning fd or negative errno.

### `sources/base-system/btrfs-progs/common/sysfs-utils.h`

- Status: `OK`
- Defines the exported sysfs helper API used by common and command code.
- - Open helpers: `sysfs_open_file`, `sysfs_open_file_rw`, `sysfs_open_fsid_file`, `sysfs_open_fsid_file_rw`, `sysfs_open_fsid_dir`.

### `sources/base-system/btrfs-progs/common/task-utils.c`

- Status: `OK`
- Implements a small task lifecycle abstraction around pthread worker threads plus periodic timerfd-based wakeups.
- - `task_init(...)`: allocates and initializes `task_info` with callbacks/private data.

### `sources/base-system/btrfs-progs/common/task-utils.h`

- Status: `OK`
- Declares task and periodic timer abstractions for asynchronous operations in `btrfs-progs`.
- - `struct periodic_info`: `timer_fd`, `wakeups_missed` accounting.

### `sources/base-system/btrfs-progs/common/tree-search.h`

- Status: `OK`
- Defines a compatibility wrapper for Btrfs tree-search ioctl argument handling across v1 and v2 interfaces.
- - `BTRFS_TREE_SEARCH_V2_BUF_SIZE` fixed at `65536` bytes for v2 payload room.

### `sources/base-system/btrfs-progs/common/units.c`

- Status: `OK`
- Implements size formatting and command-line unit-mode parsing (raw, binary IEC, decimal SI, base overrides) used by human-readable output paths.
- - `pretty_size_mode(...)`: thread-local rotating buffer wrapper around `pretty_size_snprintf` (10 slots).

### `sources/base-system/btrfs-progs/common/units.h`

- Status: `OK`
- Declares unit-mode bitfield definitions and formatting/parser APIs for size output.
- - Base constants: `UNITS_BYTES`, `UNITS_KBYTES`, `UNITS_MBYTES`, `UNITS_GBYTES`, `UNITS_TBYTES`.

### `sources/base-system/btrfs-progs/common/utils.c`

- Status: `OK`
- Large common utility implementation for `btrfs-progs`: filesystem/device discovery, mount parsing, profile checks, random helpers, global config handling, sysfs exclusive-operation checks, and assorted output helpers.
- - Filesystem/device info:

### `sources/base-system/btrfs-progs/common/utils.h`

- Status: `OK`
- Declares the main common utility interface consumed across `btrfs-progs` command and helper code.
- - `enum exclusive_operation` maps command-level exclusive tasks (`balance`, `device add/remove/replace`, `resize`, etc.).


## Integration Notes

- Folder role is inferred from source-tree position, child folders, and direct per-file research notes.
- Use child folder reports for deeper subsystem detail when this folder has many descendants.
- Risk and test signals are inherited from direct file research notes and should be checked at file level for exact evidence.
