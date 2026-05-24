# Research: sources/desktop/glib/glib/gmappedfile.c

Source group: `group-009837-25bb67fa3e5f`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/desktop/glib/glib/gmain.c`

- **Purpose**: Core GLib main-loop runtime implementation: `GMainContext`, `GMainLoop`, `GSource` lifecycle, poll integration, dispatch pipeline, built-in source types (idle/timeout/child-watch/unix-signal), and time APIs.
- **Important symbols/configuration**:
  - Core structs: `_GMainContext`, `_GSource`, `_GMainLoop`, `_GSourcePrivate`, `_GPollRec`.
  - Source flags: `G_SOURCE_READY`, `G_SOURCE_CAN_RECURSE`, `G_SOURCE_BLOCKED`.
  - Locking/ownership: `context->mutex`, `context->owner/owner_count`, `source_destroy_lock` (`GRWLock`) for destroy/unref safety.
  - Polling config: `context->poll_func` (default `g_poll`), optional `ppoll` path, wakeup fd via `GWakeup`.
  - Compile-time branches: `G_OS_UNIX`, `G_OS_WIN32`, `HAVE_PIDFD`, `HAVE_EVENTFD`, `HAVE_MACH_MACH_TIME_H`, `HAVE_PPOLL`.
- **Key runtime flow**:
  - Iteration pipeline: `prepare -> query -> poll -> check -> dispatch` (`g_main_context_iterate_unlocked()`).
  - Ready determination combines `prepare/check`, fd `revents`, and `ready_time` (monotonic deadlines).
  - Dispatch blocks non-recursive sources temporarily, executes callback, optionally auto-destroys on `FALSE`.
- **Dependencies**:
  - Internal GLib containers/threading/atomics (`GHashTable`, `GQueue`, `GPtrArray`, `GSList`, `GMutex/GCond`, atomic ops).
  - OS APIs: `poll/ppoll`, `clock_gettime`, `mach_absolute_time`, Windows performance/filetime APIs, `waitpid/waitid`, signal handling.
- **Integration role**:
  - Central eventing substrate used by higher-level GLib/GIO/GTK async operations.
  - Public convenience APIs (`g_idle_add`, `g_timeout_add`, `g_child_watch_add`, `g_main_context_invoke`) are implemented here atop generic `GSource`.
- **Risks / caveats**:
  - **Source ID reuse**: APIs repeatedly warn stale IDs can target wrong source after reuse.
  - **Threading contracts**: releasing context from non-owner is tolerated for compatibility, but documented as non-compliant and potentially future-breaking.
  - **Signal/child-watch constraints**: Unix child watch has strict POSIX behavior requirements; fallback SIGCHLD path is sensitive to external `waitpid`/signal handling.
  - **Callback lifetime hazards**: callback data may be unref’d during destroy; APIs are careful but misuse in user code can race.
  - **Recursion hazards**: calls from `prepare/check` recursion are warned; misuse can break loop semantics.
- **Study notes**:
  - Trace lifecycle by following: `g_source_attach_unlocked()`, `g_main_context_prepare_unlocked()`, `g_main_context_check_unlocked()`, `g_main_dispatch()`, `g_source_unref_internal()`.
  - Pay attention to how lock is dropped around user callbacks and `prepare/check` to avoid deadlocks and to permit reentrancy.
  - Unix signal path: pending bits set in signal handler, processed on worker context thread.

---

## `sources/desktop/glib/glib/gmain.h`

- **Purpose**: Public API/ABI contract for the main loop subsystem (`GMainContext`, `GMainLoop`, `GSource`) and related utility/time APIs.
- **Important symbols/configuration**:
  - Event and polling types: `GIOCondition`, `GPollFD`, `GPollFunc`.
  - Core callback/type contracts: `GSourceFunc`, `GSourceOnceFunc`, `GChildWatchFunc`, `GSourceFuncs`, `GSourceCallbackFuncs`, `GSourceDisposeFunc`.
  - Priorities/macros: `G_PRIORITY_*`, `G_SOURCE_REMOVE`, `G_SOURCE_CONTINUE`, `G_SOURCE_FUNC()`.
  - Feature/version gates: `GLIB_AVAILABLE_IN_*`, deprecation macros, Unix-only fd-source APIs under `#ifdef G_OS_UNIX`.
- **Dependencies**:
  - Headers from GLib core (`gpoll.h`, `gslist.h`, `gthread.h`, `gbytes.h`, `gerror.h` through related headers).
- **Integration role**:
  - Defines stable entry points consumed by applications and GLib-adjacent libraries.
  - Encodes behavioral expectations used by `gmain.c` internals (especially source callbacks and ownership APIs).
- **Risks / caveats**:
  - Several APIs are low-level and easy to misuse (`prepare/query/check/dispatch`, source-by-ID operations).
  - Deprecations signal migration paths (`g_get_current_time`, `g_mapped_file_free`-style patterns elsewhere).
  - Some convenience inline helpers (`GMainContextPusher`) require correct push/pop discipline.
- **Study notes**:
  - Treat header docs as authoritative semantics; `gmain.c` is implementation detail.
  - For custom sources, `GSourceFuncs` contracts (prepare/check/dispatch/finalize) are the key extension point.

---

## `sources/desktop/glib/glib/gmappedfile.c`

- **Purpose**: Cross-platform mapped-file implementation (`GMappedFile`) wrapping `mmap()`/Windows mapping APIs with GLib error handling and refcounting.
- **Important symbols/configuration**:
  - `struct _GMappedFile`: `contents`, `length`, `free_func`, atomic `ref_count`, Windows `mapping` handle.
  - Constructors: `g_mapped_file_new()`, `g_mapped_file_new_from_fd()`, internal `mapped_file_new_from_fd()`.
  - Lifetime: `g_mapped_file_ref/unref`, `g_mapped_file_destroy`.
  - Accessors: `g_mapped_file_get_contents/length`, `g_mapped_file_get_bytes`.
  - Build flags: `HAVE_MMAP`, `G_OS_WIN32`, `O_CLOEXEC` and `_O_BINARY` compatibility shims.
- **Dependencies**:
  - OS file/memory APIs (`open/fstat/close/mmap/munmap`, Windows `CreateFileMapping/MapViewOfFile`).
  - GLib error/path utilities (`g_set_error`, `g_file_error_from_errno`, `g_filename_display_name`), atomics, `GBytes`.
- **Integration role**:
  - Utility for efficient read-mostly file ingestion; `g_mapped_file_get_bytes()` bridges to immutable `GBytes` ecosystem.
- **Risks / caveats**:
  - Zero-length behavior differs: empty **regular** files are valid (`contents=NULL`, `length=0`), other zero-sized nodes fail (`EINVAL`).
  - Writable mapping is private copy-on-write semantics, not shared write-through.
  - Underlying file mutation after mapping can invalidate assumptions; docs advise atomic replacement patterns.
  - Large file guard on platforms where `off_t` > `gsize` prevents overflow.
- **Study notes**:
  - Error paths are detailed and user-facing; good reference for GLib-style errno-to-`GError` translation.
  - `g_mapped_file_get_bytes()` is a canonical “borrow mapped memory with ref-backed free func” pattern.

---

## `sources/desktop/glib/glib/gmappedfile.h`

- **Purpose**: Public API declaration for `GMappedFile`.
- **Important symbols/configuration**:
  - Opaque `GMappedFile` type; constructors from filename/fd; data access; ref/unref; bytes conversion.
  - Version/deprecation annotations (`g_mapped_file_get_bytes` since 2.34, `g_mapped_file_free` deprecated).
- **Dependencies**:
  - `glib/gbytes.h`, `glib/gerror.h`; relies on GLib core macros/types.
- **Integration role**:
  - Minimal stable interface exposing mapped-file functionality without leaking platform details.
- **Risks / caveats**:
  - API exposes raw pointer via `get_contents`; caller must honor lifetime/refcount and immutability expectations when sharing.
- **Study notes**:
  - Pair this header with `gmappedfile.c` to understand ownership and platform behavior not visible in signatures.

