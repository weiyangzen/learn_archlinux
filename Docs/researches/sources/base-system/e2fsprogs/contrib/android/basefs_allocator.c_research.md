# Research: sources/base-system/e2fsprogs/contrib/android/basefs_allocator.c

Source group: `group-001493-01f9520a9809`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/base-system/e2fsprogs/contrib/android/Android.bp`
- **Purpose:** Soong build rules for Android-side `e2fsprogs` contrib tools: `e2fsdroid` and `ext2simg`.
- **Important symbols/config:** `cc_binary` modules, `host_supported`, `recovery_available`, `vendor_available`, static vs shared linking split by `target.host`/`target.android`, `stl: "libc++_static"`.
- **Dependencies:** `libext2fs`, `libext2_com_err`, `libext2_misc`, `libsparse`, `libselinux`, `libcrypto`, `libcutils`, `libbase`, `liblog`, `libz`.
- **Integration role:** Defines how these binaries are built for host tools and Android targets in AOSP build graph.
- **Risks/study notes:** Linkage differs by target (host mostly static, Android mixed); behavior/debug differences can come from ABI/library variant mismatch.

### `sources/base-system/e2fsprogs/contrib/android/base_fs.c`
- **Purpose:** Implements BaseFS map read/write format and an `fsmap_format` backend (`base_fs_format`) that emits per-file ext4 block ranges.
- **Important symbols/config:** `BASE_FS_VERSION`, `basefs_parse`, `basefs_readline`, `base_fs_format` callbacks (`init/start_new_file/add_block/end_new_file/cleanup`).
- **Dependencies:** `block_range` helpers, `ext2fs_hashmap` for path→entry indexing, `fsmap` callback contract.
- **Integration role:** Used by `e2fsdroid` to generate BaseFS output (`-D`) and parse prior BaseFS input for allocator reuse (`-d` via `basefs_parse`).
- **Risks/study notes:** Assumes parsed paths are mountpoint-prefixed before `memmove`; no explicit prefix validation. Parse/write failures generally hard-fail the pipeline.

### `sources/base-system/e2fsprogs/contrib/android/base_fs.h`
- **Purpose:** Public interface for BaseFS entry model and parser.
- **Important symbols/config:** `struct basefs_entry { path, blocks }`, `extern struct fsmap_format base_fs_format`, `basefs_parse(...)`.
- **Dependencies:** `fsmap.h`, `hashmap.h`, `block_range.h`.
- **Integration role:** Shared contract between BaseFS serializer (`base_fs.c`) and allocator (`basefs_allocator.c`).
- **Risks/study notes:** Thin header; ownership/lifetime conventions for `basefs_entry` are implicit and enforced in C files.

### `sources/base-system/e2fsprogs/contrib/android/basefs_allocator.c`
- **Purpose:** Custom ext2 block allocator that preferentially reuses blocks from a BaseFS manifest to reduce image diffs.
- **Important symbols/config:** `struct base_fs_allocator`, `base_fs_alloc_load/cleanup`, allocator hook `basefs_block_allocator`, reservation logic (`exclusive_block_map`, `dedup_block_map`), logical block tracking `next_lblk`.
- **Dependencies:** libext2fs bitmap/allocation APIs, BaseFS hashmap entries, block-range consume/delete helpers, source tree `lstat` for size/type checks.
- **Integration role:** Installed into `fs->get_alloc_block2` during population; coordinates per-target file allocation via `base_fs_alloc_set_target` / `_unset_target`.
- **Risks/study notes:** Correctness relies on callback sequencing and accurate `ctx->lblk`; mismatch can shift reuse behavior. Uses fallback allocation paths that may succeed but increase output diff size.

### `sources/base-system/e2fsprogs/contrib/android/basefs_allocator.h`
- **Purpose:** Exposes allocator lifecycle and per-file target hooks.
- **Important symbols/config:** `base_fs_alloc_load`, `base_fs_alloc_cleanup`, `base_fs_alloc_set_target`, `base_fs_alloc_unset_target`.
- **Dependencies:** `ext2fs/ext2fs.h`.
- **Integration role:** Consumed by `e2fsdroid` and wired into `populate_fs2` callback flow.
- **Risks/study notes:** API assumes caller installs/uninstalls hooks consistently around population.

### `sources/base-system/e2fsprogs/contrib/android/block_list.c`
- **Purpose:** `fsmap_format` backend that writes simple block list output per regular file.
- **Important symbols/config:** `struct block_list`, `block_list_format`, range coalescing via `add_blocks_to_range`, output via `write_block_ranges(..., " ")`.
- **Dependencies:** `fsmap` traversal callbacks and `block_range` utilities.
- **Integration role:** Used by `e2fsdroid -B` to emit block listing artifacts.
- **Risks/study notes:** Skips non-regular files; depends on traversal ordering from `fsmap_iter_filsys`.

### `sources/base-system/e2fsprogs/contrib/android/block_list.h`
- **Purpose:** Declares block-list formatter export.
- **Important symbols/config:** `extern struct fsmap_format block_list_format`.
- **Dependencies:** `fsmap.h`.
- **Integration role:** Included by `e2fsdroid.c` for `-B` mode.
- **Risks/study notes:** Minimal surface; behavior entirely in implementation.

### `sources/base-system/e2fsprogs/contrib/android/block_range.c`
- **Purpose:** Utility for block range list construction, consumption, serialization.
- **Important symbols/config:** `add_blocks_to_range`, `delete_block_ranges`, `consume_next_block`, `write_block_ranges`.
- **Dependencies:** libc allocation/stdio; used by BaseFS/block-list/allocator modules.
- **Integration role:** Core shared primitive for block range compression and streaming block consumption.
- **Risks/study notes:** `new_block_range` lacks allocation failure checks; `write_block_ranges` relies on dynamic `asprintf` per segment and trailing-separator rewind logic (error handling is delicate).

### `sources/base-system/e2fsprogs/contrib/android/block_range.h`
- **Purpose:** Declares block range data structures and operations.
- **Important symbols/config:** `struct block_range`, `struct block_range_list`, function declarations.
- **Dependencies:** `ext2fs` types (`blk64_t`), std types.
- **Integration role:** Shared type system across mapping and allocation code.
- **Risks/study notes:** Callers must ensure non-empty list before `consume_next_block`.

### `sources/base-system/e2fsprogs/contrib/android/e2fsdroid.c`
- **Purpose:** Main CLI tool to populate/configure ext filesystem images for Android; optional sparse/plain I/O, BaseFS reuse, block map exports.
- **Important symbols/config:** CLI flags (`-T/-C/-S/-p/-a/-D/-d/-B/-f/-e/-s/-u/-g`), `android_configure_fs`, `base_fs_alloc_load`, `populate_fs2`, `fsmap_iter_filsys`.
- **Dependencies:** libext2fs + com_err, sparse/unix IO managers, SELinux/canned fs_config plumbing via `perms`, BaseFS and block-list formatters.
- **Integration role:** Orchestrator tying source-dir ingestion, inode metadata policy, and mapping artifact generation in one pass.
- **Risks/study notes:** Many failure paths call `exit(1)` (hard-stop behavior). UID/GID map parsing mutates option strings and has strict formatting/overlap constraints.

### `sources/base-system/e2fsprogs/contrib/android/ext2simg.c`
- **Purpose:** Converts ext image/block device data to Android sparse format (or raw), optionally CRC and gzip.
- **Important symbols/config:** flags `-c`, `-z`, `-S`; `ext_to_sparse`, `add_chunk`, overwrite-safe buffering when input/output are same file.
- **Dependencies:** libext2fs block bitmap APIs, `libsparse`, POSIX I/O/stat.
- **Integration role:** Standalone conversion utility in Android image toolchain.
- **Risks/study notes:** Enforces chunk-size cap due to sparse format and `write()` limits; whole-chunk buffering can increase memory use when overwriting input.

### `sources/base-system/e2fsprogs/contrib/android/fsmap.c`
- **Purpose:** Generic filesystem walker that iterates files/blocks and delegates handling to pluggable `fsmap_format` callbacks.
- **Important symbols/config:** `fsmap_iter_filsys`, `walk_ext_dir`, `ino_iter_blocks`, extent vs block-iterator path, hole handling in extent mode via synthetic `add_block(...,0,0)`.
- **Dependencies:** libext2fs directory/extent/block iterators, `fsmap_format` interface.
- **Integration role:** Shared traversal engine for `block_list_format` and `base_fs_format`.
- **Risks/study notes:** Callback return values are not consistently propagated for every `add_block` call path; init failure handling is implicit (no explicit NULL guard on `format->private`).

### `sources/base-system/e2fsprogs/contrib/android/fsmap.h`
- **Purpose:** Defines formatter callback ABI for filesystem mapping iteration.
- **Important symbols/config:** `struct fsmap_format` function pointers + `private` context; `fsmap_iter_filsys` declaration.
- **Dependencies:** std headers and libext2fs types.
- **Integration role:** Contract between traversal core (`fsmap.c`) and output formats (BaseFS/block-list).
- **Risks/study notes:** ABI is C-level and permissive; callback implementers must self-enforce error/ownership discipline.

### `sources/base-system/e2fsprogs/contrib/android/perms.c`
- **Purpose:** Applies Android-specific inode metadata: timestamps, SELinux labels, uid/gid/mode from fs_config, and file capabilities.
- **Important symbols/config:** `android_configure_fs`, `__android_configure_fs`, `walk_dir`, `set_timestamp`, `set_selinux_xattr`, `set_perms_and_caps`, UID/GID remap via `resolve_ugid`.
- **Dependencies:** libext2fs inode/xattr APIs, SELinux label APIs, Android fs_config/canned_fs_config interfaces, source-tree `lstat` for timestamp mirroring.
- **Integration role:** Called by `e2fsdroid` when Android configuration options are enabled; traverses whole tree and mutates inode metadata/xattrs.
- **Risks/study notes:** Timestamp behavior depends on `fixed_time` vs host `lstat` results; SELinux label lookup failures are fatal for configuration pass.

### `sources/base-system/e2fsprogs/contrib/android/perms.h`
- **Purpose:** Declares Android permission/configuration interfaces and UID/GID mapping structs.
- **Important symbols/config:** `fs_config_f`, `struct ugid_map_entry`, `struct ugid_map`, `android_configure_fs` prototype(s).
- **Dependencies:** libext2fs plus platform-conditional SELinux/Android private headers.
- **Integration role:** Shared API between `e2fsdroid` and permission application implementation.
- **Risks/study notes:** Platform-conditional branch includes a likely typo in `_WIN32` stub (`ugdi_map`), worth checking if Windows builds are in scope.

