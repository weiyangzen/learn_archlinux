# Research: sources/desktop/glib/gio/gfile.c

This per-file research document was synthesized from completed oversized-file chunk reports.
Source path: `sources/desktop/glib/gio/gfile.c`
Chunk count: 2

## Chunk Map

| Order | Bytes | Chunk report |
| --- | --- | --- |
| 1 | 0-262144 | `Docs/researches/chunks/sources/desktop/glib/gio/gfile.c/chunk-5796a570b023-00001-of-00002_research.md` |
| 2 | 262144-337725 | `Docs/researches/chunks/sources/desktop/glib/gio/gfile.c/chunk-5796a570b023-00002-of-00002_research.md` |

## Merged Chunk Research

### Chunk 1: `chunk-5796a570b023-00001-of-00002`

## CHUNK Notes — `sources/desktop/glib/gio/gfile.c` (bytes 0–262144)

### Purpose
This chunk is the core `GFile` API dispatch layer in GIO:
- Defines `GFile` as an interface (`G_DEFINE_INTERFACE`) and wires default async vfuncs in `g_file_default_init()`.
- Implements many public `g_file_*()` wrappers (sync + async + finish) that validate args, handle cancellation, and delegate to backend vfuncs.
- Provides generic fallback implementations for copy/move, metadata copy, async threading (`GTask`), and monitor/mount helpers.
- Includes constructors (`g_file_new_for_path`, `g_file_new_for_uri`, `g_file_new_tmp`) and starts `g_file_new_tmp_async` docs at chunk end.

### Important Symbols and Configuration
- Interface/vtable setup:
  - `GFileIface`, `G_FILE_GET_IFACE()`, `g_file_default_init()`.
  - Default async handlers: `g_file_real_*_async/_finish`.
- Path and identity:
  - `g_file_get_path()`, `g_file_peek_path()`, `file_peek_path_generic()` (thread-safe qdata cache with CAS to avoid read-after-free).
  - `g_file_equal()`, `g_file_hash()`, prefix/relative-path helpers.
- Copy/move core:
  - `g_file_copy()`, `g_file_move()` with backend-first then fallback strategy.
  - `file_copy_fallback()` handles symlinks, overwrite semantics, metadata, and stream transfer.
  - Fast paths (platform-conditional):  
    - Linux Btrfs reflink via `ioctl(BTRFS_IOC_CLONE)`  
    - `copy_file_range()` (`HAVE_COPY_FILE_RANGE`)  
    - `splice()` (`HAVE_SPLICE`)  
    - final fallback `copy_stream_with_progress()` read/write loop.
- Metadata handling:
  - `g_file_build_attribute_list_for_copy()`, `g_file_copy_attributes()`, `should_copy()`.
  - `g_file_set_attributes_from_info()` and default per-attribute loop.
- Async scaffolding:
  - Many `*_async_thread()` worker funcs + `g_task_run_in_thread()`.
  - Closure-based variants: `g_file_copy_async_with_closures()`, `g_file_move_async_with_closures()`.
- Compile-time feature gates:
  - `__linux__`, `HAVE_SPLICE`, `HAVE_COPY_FILE_RANGE`, `HAVE_LOFF_T`.

### Dependencies
- Internal GIO/GLib headers: `gfile.h`, `gtask.h`, `gvfs.h`, file stream/local file internals, attribute-private helpers.
- UNIX/Linux specifics:
  - `ioctl`, `splice`, `copy_file_range`, pipe sizing via `fcntl(F_SETPIPE_SZ/F_GETPIPE_SZ)`.
- Interface contracts with backend implementations (local file, GVfs backends, mounts, monitors).

### Integration Role
This file is the API “hub” between applications and backend filesystems:
- Normalizes behavior (errors/cancellation/docs) for all backends.
- Ensures operations still work when a backend lacks specific vfuncs via generic fallback paths.
- Bridges sync/async APIs consistently, including progress callback delivery on caller main context.
- Centralizes copy/move semantics and metadata propagation across local and virtual filesystems.

### Risks / Edge Cases
- TOCTOU races are explicitly acknowledged (existence checks vs atomic create/delete).
- `g_file_equal()` is path/identifier equality, not guaranteed inode/content equality across aliases.
- Fallback copy does **not** support recursive directory copy (`WOULD_RECURSE` paths).
- Metadata copy is best-effort in places (`file_copy_fallback` ignores attribute-set errors after data copy).
- Backend capability variance may return `NOT_SUPPORTED` often; behavior differs by filesystem/backend.
- Linux fast-copy syscalls may partially fail and fall back; error mapping must remain precise.
- Progress totals may be unknown (`0`) when size cannot be determined.

### Study Notes
- This chunk contains most public wrappers and default async machinery; it is foundational for understanding GIO file semantics.
- For full picture, inspect chunk 2 for:
  - remaining constructors (`g_file_new_tmp_async` implementation continuation),
  - additional operations not fully visible here (likely mount/eject/trash/measure-disk-usage continuations).

### Chunk 2: `chunk-5796a570b023-00002-of-00002`

### `sources/desktop/glib/gio/gfile.c` (chunk `5796a570b023-00002-of-00002`)

**Purpose (this chunk)**
Implements a large set of high-level `GFile` convenience APIs: temp file/dir creation (async), parse/build constructors, command-line arg resolution, mount/mountable wrappers, default app handler lookup, file content load/replace (sync+async), disk-usage measurement (sync+async), and byte-oriented loading (`GBytes`).

**Important symbols and configuration**
- `g_file_new_tmp_async()`, `g_file_new_tmp_finish()`, `g_file_new_tmp_dir_async()`, `g_file_new_tmp_dir_finish()`: async temp object creation via `GTask`.
- `g_file_parse_name()`, `g_file_new_build_filename()`, `g_file_new_build_filenamev()`: constructor helpers.
- `has_valid_scheme()` + `new_for_cmdline_arg()`: URI vs path detection for CLI args (RFC2396-style scheme parsing).
- Mounting wrappers: `g_file_mount_enclosing_volume*`, `g_file_start_mountable*`, `g_file_stop_mountable*`, `g_file_poll_mountable*`.
- Default handler resolution: `g_file_query_default_handler*` (URI-scheme first, then content type).
- Content loading:
  - `GET_CONTENT_BLOCK_SIZE` = `8192`.
  - Sync: `g_file_load_contents()`.
  - Async/partial pipeline: `LoadContentsData`, `g_file_load_partial_contents_async()`, callback chain (`open -> read -> query etag -> close`).
- Content replacing:
  - Sync: `g_file_replace_contents()`.
  - Async: `ReplaceContentsData`, `g_file_replace_contents_async()`, `g_file_replace_contents_bytes_async()`, finish API.
- Disk usage:
  - Default backend fallback: `g_file_real_measure_disk_usage()` returns `G_IO_ERROR_NOT_SUPPORTED`.
  - Async adapter: `MeasureTaskData`, `MeasureResult`, progress marshalling via `g_main_context_invoke_full()`.
- Byte APIs: `g_file_load_bytes*()` with optimized `resource://` path using `g_resources_lookup_data()`.

**Dependencies and collaborators**
- Core async infra: `GTask`, `GAsyncResult`, `GCancellable`.
- Backend polymorphism: `GFileIface` vfuncs (`measure_disk_usage`, mount/mountable ops, etc.).
- Stream layer: `GFileInputStream`, `GFileOutputStream`, `GInputStream`, `GOutputStream`.
- Metadata/dispatch: `GFileInfo`, content-type attrs, etag attrs, `GAppInfo`.
- URI/resource handling: `g_file_get_uri_scheme()`, `g_file_get_uri()`, `g_uri_unescape_string()`, `g_resources_lookup_data()`.

**Integration role**
This chunk is a façade layer between public GIO API and backend-specific `GFileIface` implementations. It standardizes:
- input validation (`g_return_*`),
- async lifecycle conventions (`source_tag`, `finish` validation),
- cross-backend error mapping (`G_FILE_ERROR` -> `G_IO_ERROR`),
- fallback behavior when vfuncs are absent (`NOT_SUPPORTED`).

**Risks and edge cases**
- `g_file_load_contents()` and async equivalents buffer full file contents in memory; large files can cause high memory growth (doubling realloc strategy).
- `g_file_replace_contents_async()` uses `g_bytes_new_static(contents, length)`; caller must keep original buffer alive until callback (explicit contract).
- Command-line parsing heuristic may classify strings with valid `scheme:` prefix as URI, which can surprise callers expecting relative path semantics.
- Some close errors are intentionally ignored on read paths, which can mask close-time issues (acceptable for read-mostly semantics, but worth noting).
- Progress callbacks for disk usage are marshalled to task main context; callback thread assumptions must match this model.

**Study notes**
- The async design pattern is very consistent: `*_async()` creates `GTask`, internal callbacks/thread worker, `*_finish()` validates tag/object and propagates result.
- ETag handling is integrated into both load and replace paths and is central for optimistic concurrency workflows.
- `resource://` handling in `g_file_load_bytes()` is a notable fast path that avoids copying embedded resource data.
- Mount/mountable APIs are thin wrappers; real behavior lives in backend vfuncs, so backend capability determines feature support.
