# Research: sources/desktop/glib/gio/glocalfileinputstream.h

Source group: `group-009766-2d11871339da`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/desktop/glib/gio/glocalfile.c`
- **Purpose:** Main native-filesystem `GFile` backend (`GLocalFile`), implementing most `GFileIface` operations for local paths.
- **Important symbols/config:** `GLocalFile{ filename }`; `local_writable_attributes`/`local_writable_namespaces`; platform split (`G_OS_WIN32`, `HAVE_*` feature macros); `g_local_file_file_iface_init()` wiring all operations.
- **Core behavior:** Path/URI conversion, parent/relative path logic, info queries, open/create/replace/read-write streams, delete/move/rename, trash, monitor creation, and disk-usage traversal.
- **Dependencies:** `glocalfileinfo.*`, `glocalfileenumerator.*`, `glocalfileinputstream.*`, `glocalfileoutputstream.*`, `glocalfileiostream.*`, `glocalfilemonitor.*`, mount APIs (`gunixmounts`), portal trash (`gtrashportal`), GVfs callbacks.
- **Integration role:** Central adapter between high-level GIO file APIs and local OS syscalls; also notifies GVfs via `local_file_moved`/`local_file_removed`.
- **Risks:** Very high platform/feature branching; TOCTOU windows around rename/trash checks; mount/trash edge cases (bind mounts, overlayfs, symlink expansion); cached mount info staleness; large recursive operations.
- **Study notes:** Track `g_local_file_file_iface_init()` first, then deep-dive trash flow (`g_local_file_trash()`), mountpoint resolution helpers, and `g_local_file_measure_disk_usage()` recursion/openat strategy.

## `sources/desktop/glib/gio/glocalfile.h`
- **Purpose:** Internal public header for `GLocalFile` type and helper APIs.
- **Important symbols/config:** Type macros, `_g_local_file_get_type()`, `_g_local_file_new()`, `_g_local_file_get_filename()`, `g_local_file_new_from_dirname_and_basename()`, `_g_local_file_find_topdir_for()`, `_g_local_file_trash_macos()`.
- **Dependencies:** `gio/giotypes.h`.
- **Integration role:** Declares cross-file entry points used by monitor/enumerator/info/other local backend pieces.
- **Risks:** Mostly low; correctness relies on callers respecting canonical-path assumptions documented in implementation.
- **Study notes:** Keep `_g_local_file_new()` vs `g_local_file_new_from_dirname_and_basename()` semantics in mind for perf-sensitive path composition.

## `sources/desktop/glib/gio/glocalfileenumerator.c`
- **Purpose:** Implements `GLocalFileEnumerator` for directory listing plus per-entry metadata retrieval.
- **Important symbols/config:** `GLocalFileEnumerator` fields (`matcher`, `reduced_matcher`, parent info cache, platform dir handle); `CHUNK_SIZE`; Unix `DirEntry` buffering/sorting path.
- **Core behavior:** Opens directory, iterates entries, skips `.`/`..`, fetches info via `_g_local_file_info_get()`, ignores transient `NOT_FOUND` races.
- **Dependencies:** `glocalfileinfo.*`, `gioerror.h`, `GCancellable`; Unix `opendir/readdir` or `GDir` on Win32.
- **Integration role:** Used by `g_local_file_enumerate_children()` in `glocalfile.c`.
- **Risks:** Race between `readdir` and `stat`; platform divergence (`d_type` unknown -> extra stats); inode-sort comparator uses subtraction (potential narrowing/ordering quirks).
- **Study notes:** Understand reduced matcher optimization (`NOSTAT_ATTRIBUTES + standard::type`) to avoid unnecessary stats when `dirent` already provides file type.

## `sources/desktop/glib/gio/glocalfileenumerator.h`
- **Purpose:** Type declarations and constructor for local file enumerator.
- **Important symbols/config:** Type macros and `_g_local_file_enumerator_new(...)`.
- **Dependencies:** `gfileenumerator.h`, `glocalfile.h`.
- **Integration role:** Interface contract consumed by `glocalfile.c`.
- **Risks:** Low; mainly ABI/type wiring.
- **Study notes:** Constructor accepts attribute mask + query flags, so caller controls metadata cost.

## `sources/desktop/glib/gio/glocalfileinfo.c`
- **Purpose:** Metadata engine for local files: querying rich `GFileInfo` and applying attribute updates.
- **Important symbols/config:** `_g_local_file_info_get()`, `_g_local_file_info_get_from_fd()`, `_g_local_file_info_set_attribute()`, `_g_local_file_info_set_attributes()`; `GLocalParentFileInfo`; UID/GID caches; hidden-file cache; xattr/SELinux support blocks.
- **Core behavior:** Translates stat/statx + symlink handling into GIO attributes; computes content type/icons/thumbnails/etag/file IDs; resolves owner/group names; handles xattrs, SELinux context, mode/uid/gid/timestamps/symlink-target writes.
- **Dependencies:** `glocalfileinfo.h` stat abstraction, `gfileinfo`/attribute internals, content-type internals, GVfs extension hooks, optional SELinux/xattr libc APIs.
- **Integration role:** Shared metadata/read-write backend used by local file object, enumerator, and streams.
- **Risks:** Complex conditional compilation and OS-specific behavior; access checks via `g_access()` are imperfect for ACL-heavy setups; hidden-cache TTL can momentarily stale; xattr escaping/unescaping must stay symmetric.
- **Study notes:** Follow attribute matcher gating to understand performance; in setters, note intentional ordering: symlink recreation -> ownership -> mode -> times -> backend extensions.

## `sources/desktop/glib/gio/glocalfileinfo.h`
- **Purpose:** Defines local stat abstraction layer (`statx` when available, fallback to `stat`) and metadata helper APIs.
- **Important symbols/config:** `GLocalFileStat`, `GLocalFileStatField`, wrappers (`g_local_file_stat/lstat/fstat/fstatat`), inline accessors `_g_stat_*`, `G_LOCAL_FILE_INFO_NOSTAT_ATTRIBUTES`.
- **Dependencies:** libc stat headers, glib private stdio wrappers, optional `statx`/`sysmacros`.
- **Integration role:** Normalizes low-level file-stat semantics for all local GIO components.
- **Risks:** Feature-dependent field availability (`mask_required` failures with `ERANGE`/`ENOSYS`); callers must handle partial capability.
- **Study notes:** This file is the portability pivot; understanding it clarifies many `#ifdef` branches in `glocalfile.c` and `glocalfileinfo.c`.

## `sources/desktop/glib/gio/glocalfileinputstream.c`
- **Purpose:** `GFileInputStream` implementation backed by a native file descriptor.
- **Important symbols/config:** private `fd` and `do_close`; read/close/seek/tell/query_info vfuncs; Unix `GFileDescriptorBased` interface.
- **Core behavior:** EINTR-aware blocking reads with cancellation checks, descriptor-based seek/tell, metadata query via `_g_local_file_info_get_from_fd()`.
- **Dependencies:** `glocalfileinfo.*`, `gioerror`, POSIX `read/lseek`, Win32 io headers for portability.
- **Integration role:** Returned by local-file read paths and embedded in `GLocalFileIOStream`.
- **Risks:** Descriptor ownership is subtle (`do_close` toggled externally); seek/tell behavior depends on underlying fd type (pipe/socket may fail).
- **Study notes:** Inspect interaction with `_g_local_file_input_stream_set_do_close()` in iostream wrapper to avoid double-close bugs.

## `sources/desktop/glib/gio/glocalfileinputstream.h`
- **Purpose:** Type declaration and constructor for local fd-backed input stream.
- **Important symbols/config:** `_g_local_file_input_stream_new(fd)` and `_g_local_file_input_stream_set_do_close()`.
- **Dependencies:** `gio/gfileinputstream.h`.
- **Integration role:** Shared between local read operation and local IO stream composition.
- **Risks:** Low in header; lifetime/ownership rules enforced in `.c`.
- **Study notes:** `set_do_close(FALSE)` is the key escape hatch for shared-fd scenarios.

## `sources/desktop/glib/gio/glocalfileiostream.c`
- **Purpose:** `GFileIOStream` composition of local output + input streams around one fd.
- **Important symbols/config:** `_g_local_file_io_stream_new()`, custom close path `_g_local_file_output_stream_really_close()`.
- **Core behavior:** Reuses output stream fd to create input stream; disables per-stream close; final close delegated to output-stream “real” close.
- **Dependencies:** `glocalfileoutputstream.*`, `glocalfileinputstream.*`, `glocalfileinfo.h`.
- **Integration role:** Implements local readwrite/create_readwrite/replace_readwrite operations from `glocalfile.c`.
- **Risks:** Close-path error handling is asymmetric (intermediate closes ignored intentionally); fd ownership coupling requires discipline.
- **Study notes:** Read this with output-stream implementation to understand durability/fsync/replace semantics end-to-end.

## `sources/desktop/glib/gio/glocalfileiostream.h`
- **Purpose:** Type declaration and constructor for local file IO stream.
- **Important symbols/config:** `_g_local_file_io_stream_new(GLocalFileOutputStream*)`.
- **Dependencies:** `gio/gfileiostream.h`, `glocalfileoutputstream.h`.
- **Integration role:** Public internal bridge between output-stream layer and combined IO abstraction.
- **Risks:** Minimal; primarily structural.
- **Study notes:** Confirms object holds separate `GInputStream*` and `GOutputStream*` members sharing one fd lifecycle.

## `sources/desktop/glib/gio/glocalfilemonitor.c`
- **Purpose:** Abstract local file monitor framework plus event-queue/rate-limiting logic used by concrete backend monitors.
- **Important symbols/config:** `GFileMonitorSource`, `PendingChange`, `QueuedEvent`; `DEFAULT_RATE_LIMIT`; `VIRTUAL_CHANGES_DONE_DELAY`; `g_file_monitor_source_handle_event()` state machine.
- **Core behavior:** Cross-thread event queuing, CHANGED coalescing, delayed CHANGES_DONE_HINT emission, move/rename translation based on monitor flags, dispatch in owner `GMainContext`.
- **Dependencies:** GSource/GMainContext, `glocalfile` helpers for child `GFile` creation, IO module extension points for monitor backend selection, Unix mount monitor for unmount emulation.
- **Integration role:** Shared monitor substrate; instantiated by `g_local_file_monitor_new_for_path()` / `_new_in_worker()`, then concrete backend `start()` receives normalized path components.
- **Risks:** Concurrency complexity (mutex + weak refs + cross-thread dispatch); potential queue growth if consumer context stalls; behavior differences across `WATCH_MOVES`/`SEND_MOVED` flags can surprise clients.
- **Study notes:** Best entry points are `g_file_monitor_source_handle_event()` and `g_file_monitor_source_dispatch()`; then examine how extension-point selection chooses local vs NFS monitor implementations.

