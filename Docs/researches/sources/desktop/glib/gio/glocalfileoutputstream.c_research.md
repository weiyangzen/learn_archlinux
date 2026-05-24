# Research: sources/desktop/glib/gio/glocalfileoutputstream.c

Source group: `group-009767-b67da252b824`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/desktop/glib/gio/glocalfilemonitor.h`
- **Purpose:** Internal base type for local filesystem monitors (`GLocalFileMonitor`), plus extension-point constants for backend implementations.
- **Important symbols/config:** `GLocalFileMonitor` struct embeds `GFileMonitor`; class vfuncs `is_supported()` and `start(...)`; extension points `gio-local-file-monitor` and `gio-nfs-file-monitor`; `mount_notify` flag.
- **Dependencies:** `gio/gfilemonitor.h`, internal `gunixmounts.h`; Unix-only type export guard for `g_local_file_monitor_get_type()`.
- **Integration role:** Factory/worker entry points (`g_local_file_monitor_new_for_path()`, `_new_in_worker()`) are consumed by local file code and GLib internals; backend implementations call `g_file_monitor_source_handle_event()`.
- **Risks:** ABI-sensitive internal struct fields (`source`, mount monitor state); backend correctness depends on proper event normalization and mount-change handling.
- **Study notes:** Track how extension-point implementations map to this class and where `GFileMonitorSource` is created/owned.

## `sources/desktop/glib/gio/glocalfileoutputstream.c`
- **Purpose:** Concrete local-file `GFileOutputStream` implementation with write/seek/truncate/query and robust replace/create/append/open paths.
- **Important symbols/config:** Private fields (`fd`, temp/original/backup filenames, etag, `sync_on_close`, `do_close`); `BACKUP_EXTENSION "~"`; Unix `writev` ABI check macro; `O_CLOEXEC` fallback; replacement helper `handle_overwrite_open()`.
- **Dependencies:** POSIX I/O (`open`, `write`, `writev`, `ftruncate`, `lseek`, `link`, `rename`), GLib/GIO error + cancellable APIs, local stat/info helpers (`glocalfileinfo.h`), Windows compatibility branches.
- **Integration role:** Backend for local file operations (`_open`, `_create`, `_append`, `_replace`), including ETag validation and backup semantics used by higher-level `GFile` APIs.
- **Risks:** Complex cross-platform overwrite logic; symlink/hardlink race/security edges (`O_NOFOLLOW` availability); partial failure cleanup path correctness; ETag mismatch handling; backup failures can block writes.
- **Study notes:** Read close path + replacement strategy as state machine: open/validate -> temp-or-inplace write -> fsync/rename/backup -> final etag generation.

## `sources/desktop/glib/gio/glocalfileoutputstream.h`
- **Purpose:** Internal declarations for `GLocalFileOutputStream` type and constructor/operation helpers.
- **Important symbols/config:** Internal API surface `_g_local_file_output_stream_*`; `set_do_close()` and `really_close()` split; fd accessor hack `_get_fd()` for non-Unix consumers.
- **Dependencies:** `gio/gfileoutputstream.h`, `GCancellable`, `GFileInfo`, `GFileCreateFlags`.
- **Integration role:** Shared internal contract between local file implementation layers and platform-specific callers.
- **Risks:** Underscored/internal API, so coupling is tight; misuse of `_set_do_close()` can leak/double-close fds.
- **Study notes:** Compare declarations with `.c` behavior to understand lifecycle expectations and ownership.

## `sources/desktop/glib/gio/glocalvfs.c`
- **Purpose:** Local `GVfs` implementation for `file:` and filesystem path handling.
- **Important symbols/config:** Registers as `GVfs` extension `"local"`; URI schemes list `{ "file" }`; parse-name logic supports `file:` URIs and `~` expansion.
- **Dependencies:** `glocalfile`, `gdummyfile`, GIOModule extension registration, Unix passwd lookup (`g_unix_get_passwd_entry`) for `~user`.
- **Integration role:** Default local VFS adapter producing `GFile` instances from paths/URIs/parse names.
- **Risks:** Behavior differs by platform (Unix user-home lookup vs fallback); invalid UTF-8/URI conversion falls back to dummy/local behavior that callers must handle.
- **Study notes:** Follow `parse_name()` branches carefully; this function defines many user-visible path parsing semantics.

## `sources/desktop/glib/gio/glocalvfs.h`
- **Purpose:** Type and constructor declarations for internal local `GVfs`.
- **Important symbols/config:** `_g_local_vfs_get_type()`, `_g_local_vfs_new()`, standard GObject type macros.
- **Dependencies:** `gio/giotypes.h`.
- **Integration role:** Minimal header for instantiating/registering local VFS implementation.
- **Risks:** Internal-only naming indicates non-stable ABI.
- **Study notes:** Primarily structural; semantics are in `glocalvfs.c`.

## `sources/desktop/glib/gio/gmarshal-internal.c`
- **Purpose:** Internal generated-style signal marshaller implementations for GIO/GObject signal signatures.
- **Important symbols/config:** Pairs of marshallers for each signature (`...` and `...v` varargs forms); debug/non-debug value access macros; `G_CCLOSURE_SWAP_DATA` handling; ownership/ref-copy logic for object/string/boxed/variant args.
- **Dependencies:** `glib-object.h`, `GClosure`/`GValue` internals, signal static-scope flags.
- **Integration role:** Runtime glue converting generic `GValue`/`va_list` invocations into typed callback calls for internal signals.
- **Risks:** Non-debug mode directly peeks `GValue` internals (explicitly unsupported outside core); wrong signature wiring causes UB; ref/copy mismatches can leak or UAF.
- **Study notes:** Treat as generated ABI glue; verify any new signal signatures are mirrored in `.list` + header + C marshaller set.

## `sources/desktop/glib/gio/gmarshal-internal.h`
- **Purpose:** Internal prototypes for all marshaller functions in `gmarshal-internal.c`.
- **Important symbols/config:** `G_GNUC_INTERNAL` visibility; signature naming convention maps return/arg types.
- **Dependencies:** `glib-object.h`.
- **Integration role:** Compile-time contract for internal signal registration sites using custom marshallers.
- **Risks:** Header/C mismatch causes link/runtime failures.
- **Study notes:** Use this file as canonical list when searching call sites for specific marshaller signatures.

## `sources/desktop/glib/gio/gmarshal-internal.list`
- **Purpose:** Signature manifest used to generate/track internal marshallers.
- **Important symbols/config:** One line per signature (e.g. `VOID:OBJECT,VARIANT`).
- **Dependencies:** Build tooling or generation scripts (not shown here).
- **Integration role:** Source-of-truth list that should correspond to header prototypes and C implementations.
- **Risks:** Drift between list and generated/checked-in code.
- **Study notes:** Useful for quick inventory of internal signal ABI shapes in this GIO slice.

## `sources/desktop/glib/gio/gmemoryinputstream.c`
- **Purpose:** In-memory `GInputStream` backed by appended `GBytes` chunks, with seekable and pollable interfaces.
- **Important symbols/config:** Private state `chunks/len/pos`; constructors from raw data/bytes; read/skip/seek/truncate behavior; async `skip`/`close` via immediate `GTask`.
- **Dependencies:** `GInputStream`, `GSeekable`, `GPollableInputStream`, `GTask`, `GBytes`, GLib list/memory APIs.
- **Integration role:** Lightweight stream for APIs requiring `GInputStream` over existing memory buffers.
- **Risks:** `g_slist_append` per chunk is O(n); repeated small appends can degrade; no truncate support by design; close is no-op (resource semantics differ from fd streams).
- **Study notes:** Read path iterates chunk list from current position each call; consider access patterns when evaluating performance.

## `sources/desktop/glib/gio/gmemoryinputstream.h`
- **Purpose:** Public API/type declaration for `GMemoryInputStream`.
- **Important symbols/config:** Constructors (`new`, `new_from_data`, `new_from_bytes`) and appenders (`add_data`, `add_bytes`); reserved class padding for ABI evolution.
- **Dependencies:** `<gio/ginputstream.h>`, include-guard rule requiring `<gio/gio.h>`.
- **Integration role:** Stable public frontend for memory-backed input streams.
- **Risks:** Caller ownership expectations around `add_data` destroy notifier and lifetime of provided memory.
- **Study notes:** `new_from_data()` and `add_data()` accept `len == -1` as NUL-terminated text shortcut.

## `sources/desktop/glib/gio/gmemorymonitor.c`
- **Purpose:** Defines `GMemoryMonitor` interface and its `low-memory-warning` signal; exposes default singleton accessor.
- **Important symbols/config:** Interface requires `GInitable`; extension point lookup key `G_MEMORY_MONITOR_EXTENSION_POINT_NAME`; env hint `GIO_USE_MEMORY_MONITOR`; signal argument type `GMemoryMonitorWarningLevel`.
- **Dependencies:** GIOModule default-extension machinery, GObject signal system.
- **Integration role:** Common API contract across backend implementations (D-Bus, portal, PSI, poll, etc.).
- **Risks:** Singleton + signal emission context constraints (global default main context) can surprise thread-sensitive consumers.
- **Study notes:** Backend selection is indirect through extension-point priorities and init success.

## `sources/desktop/glib/gio/gmemorymonitor.h`
- **Purpose:** Public interface declaration for memory-pressure monitoring.
- **Important symbols/config:** Extension-point constant `"gio-memory-monitor"`; `G_DECLARE_INTERFACE`; vfunc slot `low_memory_warning`; `g_memory_monitor_dup_default()`.
- **Dependencies:** `gio/giotypes.h`.
- **Integration role:** Public entry point apps use to subscribe to low-memory notifications.
- **Risks:** Interface-only; behavior/availability depends on runtime backend plugins.
- **Study notes:** Warning level type is byte-like enum elsewhere; app code should treat as severity signal, not exact metric.

## `sources/desktop/glib/gio/gmemorymonitorbase.c`
- **Purpose:** Abstract helper base for memory monitor implementations, including throttled signal emission and memory-ratio query utility.
- **Important symbols/config:** `RECOVERY_INTERVAL_SEC` (=15s per warning level); per-level last-trigger timestamps; `g_memory_monitor_base_query_mem_ratio()`; enum-to-byte mapping (low=50, medium=100, critical=255); global-main-context dispatch via `g_main_context_invoke_full`.
- **Dependencies:** `GMemoryMonitor`, `GInitable`, platform memory APIs (`sysinfo`/`sysconf`), weak refs.
- **Integration role:** Shared behavior for newer implementations (`poll`, `psi`) to avoid flood and normalize warning levels.
- **Risks:** Ratio availability platform-dependent (`-1.0` sentinel); throttling may hide rapid pressure oscillations; enum range assertions are hard-fail in invalid use.
- **Study notes:** Emission is intentionally indirect to enforce singleton signal context guarantees.

## `sources/desktop/glib/gio/gmemorymonitorbase.h`
- **Purpose:** Declares abstract base type and helper APIs for monitor implementations.
- **Important symbols/config:** `GMemoryMonitorLowMemoryLevel` internal enum (`LOW/MEDIUM/CRITICAL` + invalid/count), helpers `send_event_to_user()`, `level_enum_to_byte()`, `query_mem_ratio()`.
- **Dependencies:** `glib-object.h` plus `GMemoryMonitorWarningLevel` from included headers at compile sites.
- **Integration role:** Internal API for backend implementations, not general app usage.
- **Risks:** Mixing internal low-level enum with public warning-level byte requires careful conversion.
- **Study notes:** Watch for compatibility of new warning levels with fixed-size arrays indexed by enum.

## `sources/desktop/glib/gio/gmemorymonitordbus.c`
- **Purpose:** `GMemoryMonitor` backend consuming system D-Bus `org.freedesktop.LowMemoryMonitor`.
- **Important symbols/config:** Extension implementation name `"dbus"` priority 30; watches system bus name and creates `GDBusProxy`; forwards `LowMemoryWarning(y)` signal.
- **Dependencies:** `GDBusProxy`, `g_bus_watch_name`, `GInitable`, cancellable lifecycle.
- **Integration role:** Preferred native backend when LowMemoryMonitor service exists.
- **Risks:** Async proxy creation races with object teardown handled via cancellation/signal cleanup; no warnings if service missing except debug logs.
- **Study notes:** Compare with portal backend; both forward same warning signal but on different buses/interfaces.

## `sources/desktop/glib/gio/gmemorymonitordbus.h`
- **Purpose:** Final type declaration for D-Bus memory monitor backend.
- **Important symbols/config:** `G_DECLARE_FINAL_TYPE (GMemoryMonitorDBus, ...)`.
- **Dependencies:** `glib-object.h`.
- **Integration role:** Internal type exposure for module registration/build.
- **Risks:** None beyond standard internal ABI constraints.
- **Study notes:** Behavior entirely in `.c`; header is structural.

## `sources/desktop/glib/gio/gmemorymonitorpoll.c`
- **Purpose:** Fallback `GMemoryMonitor` backend polling free-memory ratio on timer.
- **Important symbols/config:** Ext-point name `"poll"` priority 10; default interval 10s; thresholds: `<0.4 low`, `<0.3 medium`, `<0.2 critical`; construct-only test properties `mem-free-ratio` and `poll-interval-ms`.
- **Dependencies:** `GMemoryMonitorBase` helpers, GLib worker main context, timeout sources, weak refs.
- **Integration role:** Lower-priority backup when richer mechanisms unavailable.
- **Risks:** Polling granularity can miss spikes; ratio-only heuristic is coarse; property unit logic mixes ms with GLib time constants and should be reviewed carefully.
- **Study notes:** Signals still throttled by base class; callback runs on worker context, then emits on default context via base helper.

## `sources/desktop/glib/gio/gmemorymonitorpoll.h`
- **Purpose:** Final type declaration for poll backend.
- **Important symbols/config:** Derives from `GMemoryMonitorBase`; available since 2.86.
- **Dependencies:** `gmemorymonitorbase.h`.
- **Integration role:** Internal/publicly versioned type for this backend module.
- **Risks:** Header guard comment typo (`PSI`) is cosmetic but worth noting.
- **Study notes:** Feature-gated by GLib version macro `GIO_AVAILABLE_IN_2_86`.

## `sources/desktop/glib/gio/gmemorymonitorportal.c`
- **Purpose:** `GMemoryMonitor` backend for Flatpak/portal environments via session bus portal API.
- **Important symbols/config:** Extension `"portal"` priority 40 (highest here); checks `glib_should_use_portal()`; connects to `org.freedesktop.portal.MemoryMonitor` and forwards `LowMemoryWarning(y)`.
- **Dependencies:** portal support helpers, generated portal DBus bindings include (`xdp-dbus.h`), `GDBusProxy`, `GInitable`.
- **Integration role:** Preferred backend in sandbox/portal scenarios.
- **Risks:** Fails init when portal unavailable or no owner; strict dependence on portal runtime.
- **Study notes:** Priority ordering suggests portal > dbus > psi > poll when all are loadable and selected by extension mechanism.

## `sources/desktop/glib/gio/gmemorymonitorportal.h`
- **Purpose:** Final type declaration for portal backend.
- **Important symbols/config:** `G_DECLARE_FINAL_TYPE (GMemoryMonitorPortal, ...)`.
- **Dependencies:** `glib-object.h`.
- **Integration role:** Type visibility for module build/registration.
- **Risks:** Minimal; implementation details are in `.c`.
- **Study notes:** No extra API surface beyond type identity.

## `sources/desktop/glib/gio/gmemorymonitorpsi.c`
- **Purpose:** Linux PSI-based `GMemoryMonitor` backend using `memory.pressure` triggers.
- **Important symbols/config:** Extension `"psi"` priority 20; trigger window `PSI_WINDOW_SEC=2`; per-level trigger config (`some/full` + thresholds); construct-only `proc-path` override for tests; custom `GSource` with unix fd polling.
- **Dependencies:** `GMemoryMonitorBase`, Linux `/proc/*/cgroup` and `/sys/fs/cgroup/.../memory.pressure`, nonblocking fd I/O, GLib worker context.
- **Integration role:** Event-driven kernel-pressure backend, more reactive than polling, used when service-based monitors are unavailable.
- **Risks:** Linux/cgroupv2-specific assumptions (`0::` format); setup failure aborts backend; fd/source lifetime must match object finalization; path override mode changes poll condition (`G_IO_IN` vs `G_IO_PRI`).
- **Study notes:** Important flow: resolve cgroup path -> open per-level PSI trigger fd -> write trigger spec -> attach source -> on readiness send throttled warning via base class.

## `sources/desktop/glib/gio/gmemorymonitorpsi.h`
- **Purpose:** Final type declaration for PSI backend.
- **Important symbols/config:** Derives from `GMemoryMonitorBase`; available since 2.86.
- **Dependencies:** `gmemorymonitorbase.h`, `glib-object.h`.
- **Integration role:** Type exposure for PSI backend registration/use.
- **Risks:** None beyond backend availability constraints.
- **Study notes:** Keep synchronized with `.c` properties and versioning when extending PSI backend.

