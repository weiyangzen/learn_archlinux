# Research: sources/desktop/glib/gio/inotify/ginotifyfilemonitor.c

Source group: `group-009787-5b10329df891`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/desktop/glib/gio/inotify/ginotifyfilemonitor.c`
- **Purpose**: Implements `GInotifyFileMonitor`, the GIO local file-monitor backend adapter that plugs Linux inotify into `GLocalFileMonitor`.
- **Important symbols/config**: `G_DEFINE_TYPE_WITH_CODE(... g_io_extension_point_implement(..., "inotify", 20))`; `g_inotify_file_monitor_is_supported()` calls `_ih_startup()`; `start()` creates `inotify_sub` via `_ih_sub_new()` and registers with `_ih_sub_add()`; `cancel()` calls `_ih_sub_cancel()` + `_ih_sub_free()`.
- **Dependencies**: GObject/GIO monitor classes, `inotify-helper.h` API, extension point `G_LOCAL_FILE_MONITOR_EXTENSION_POINT_NAME`.
- **Integration role**: Entry point from high-level GIO monitor API into the inotify subsystem (`helper`/`path`/`kernel` layers).
- **Risks**: `finalize()` asserts subscription already canceled; lifecycle misuse triggers assertion in debug builds. Startup assumes `_ih_startup()` already succeeded.
- **Study notes**: This file is thin glue; behavior is mostly delegated to `inotify-helper.c`.

## FILE: `sources/desktop/glib/gio/inotify/ginotifyfilemonitor.h`
- **Purpose**: Public/internal type declaration header for `GInotifyFileMonitor`.
- **Important symbols/config**: Type macros (`G_TYPE_INOTIFY_FILE_MONITOR`, cast/check macros), class struct extending `GLocalFileMonitorClass`, `g_inotify_file_monitor_get_type()`.
- **Dependencies**: `glib-object.h`, `gio/gfilemonitor.h`, `gio/glocalfilemonitor.h`, `gio/giomodule.h`.
- **Integration role**: Declares monitor class used by `ginotifyfilemonitor.c` and GType system.
- **Risks**: Macro-heavy legacy header; misuse of cast/check macros can hide type issues in non-debug builds.
- **Study notes**: No behavior here; purely ABI/type surface.

## FILE: `sources/desktop/glib/gio/inotify/inotify-helper.c`
- **Purpose**: Coordination layer between subscriptions and lower-level watch/event systems; maps raw inotify events to `GFileMonitorEvent`.
- **Important symbols/config**: Global lock `G_LOCK_DEFINE(inotify_lock)` shared with kernel/missing modules; `_ih_startup()`, `_ih_sub_add()`, `_ih_sub_cancel()`; `ih_event_callback()` converts/massages events; `ih_mask_to_EventFlags()`.
- **Dependencies**: `inotify-path`, `inotify-missing`, GLib/GIO monitor source handling (`g_file_monitor_source_handle_event`), Linux `inotify.h`, `stat()`.
- **Integration role**: Central event translation and subscription lifecycle manager; bridges `_ip_*` callbacks to GIO event emission.
- **Risks**: Event mapping drops many masks (`-1` sentinel). Move pairing assumptions noted in comments; kernel behavior ambiguity could cause misclassification. Uses lock around public APIs but callback logic complexity is high.
- **Study notes**: Special handling for `IN_CREATE` emits synthetic `CHANGES_DONE_HINT` for non-`creat()` scenarios to reduce user-visible lag.

## FILE: `sources/desktop/glib/gio/inotify/inotify-helper.h`
- **Purpose**: Minimal interface for helper-layer startup and subscription management.
- **Important symbols/config**: `_ih_startup`, `_ih_sub_add`, `_ih_sub_cancel`.
- **Dependencies**: `inotify-sub.h`.
- **Integration role**: Used by `ginotifyfilemonitor.c` and likely peers needing helper entrypoints.
- **Risks**: Internal-style API with weak namespacing (`_ih_*`), easy to misuse outside intended initialization order.
- **Study notes**: Keep call order in mind: startup before add/cancel.

## FILE: `sources/desktop/glib/gio/inotify/inotify-kernel.c`
- **Purpose**: Low-level kernel event ingestion and dispatch source; manages inotify FD, buffering, move pairing, and wakeup strategy.
- **Important symbols/config**: `InotifyKernelSource`; constants `MAX_EVENT_SIZE`, `BOREDOM_SLEEP_TIME`, `MOVE_PAIR_DELAY`, `MOVE_PAIR_DISTANCE`; `_ik_startup`, `_ik_watch`, `_ik_ignore`; custom `GSource` dispatch.
- **Dependencies**: Linux inotify syscalls (`inotify_init1`, `inotify_add_watch`, `inotify_rm_watch`), GLib main-context worker source APIs, optional `libinotify-kqueue` backend compile paths.
- **Integration role**: Produces `ik_event_t` stream for `inotify-path.c` via callback; handles pairing `IN_MOVED_FROM`/`IN_MOVED_TO` with cookie hash.
- **Risks**: Complex dispatch timing and boredom mode can be subtle; pairing heuristics bounded by time/queue distance may mispair under heavy load. Some errors are fatal (`g_error`) rather than recoverable.
- **Study notes**: Queue invariant is asserted (`queue non-empty iff unmatched_moves non-empty`), useful for debugging move-state issues.

## FILE: `sources/desktop/glib/gio/inotify/inotify-kernel.h`
- **Purpose**: Declares kernel-event struct and watch/control API.
- **Important symbols/config**: `ik_event_t` fields (`wd`, `mask`, `cookie`, `pair`, `timestamp`, etc.); `_ik_startup`, `_ik_watch`, `_ik_ignore`, `_ik_event_free`; additional declared diagnostics (`_ik_move_stats`, `_ik_mask_to_string`, `_ik_event_new_dummy`).
- **Dependencies**: GLib integer/boolean types.
- **Integration role**: Contract between kernel source and path/helper layers.
- **Risks**: Header declares symbols not shown in provided implementation snippet; version skew or split implementation may exist elsewhere.
- **Study notes**: Pair semantics are asymmetric by design (`event1->pair == event2`, `event2->pair == NULL`).

## FILE: `sources/desktop/glib/gio/inotify/inotify-missing.c`
- **Purpose**: Tracks subscriptions whose paths are temporarily unavailable and periodically retries watch setup.
- **Important symbols/config**: `missing_sub_list`, periodic timer `SCAN_MISSING_TIME` (4 seconds), `_im_add`, `_im_rm`, `_im_startup`, `im_scan_missing`.
- **Dependencies**: `inotify-path` (`_ip_start_watching`), shared `inotify_lock`, GLib timeout source on worker context.
- **Integration role**: Recovery path for deleted/moved/unmounted watched dirs; reactivates subscriptions and emits callback when available.
- **Risks**: Poll-based retry interval may delay recovery. List operations rely on lock discipline and stable `inotify_sub*` lifetimes.
- **Study notes**: Callback (`missing_cb`) is invoked under lock path during scan; watch for lock-order implications with downstream handlers.

## FILE: `sources/desktop/glib/gio/inotify/inotify-missing.h`
- **Purpose**: Header for missing-subscription management APIs.
- **Important symbols/config**: `_im_startup`, `_im_add`, `_im_rm`, `_im_diag_dump` (declared).
- **Dependencies**: `inotify-sub.h`, `GIOChannel` type.
- **Integration role**: Used by helper/path modules for deferred watch restoration.
- **Risks**: `_im_diag_dump` is declared but not present in provided source snippet; may exist in omitted code or be stale declaration.
- **Study notes**: Internal/private API; underscores indicate non-public stability expectations.

## FILE: `sources/desktop/glib/gio/inotify/inotify-path.c`
- **Purpose**: Middle layer mapping subscriptions to watched directories/files and routing kernel events to relevant subscribers.
- **Important symbols/config**: Hash maps `path_dir_hash`, `sub_dir_hash`, `wd_dir_hash`, `wd_file_hash`; masks `IP_INOTIFY_DIR_MASK`, `IP_INOTIFY_FILE_MASK`; core APIs `_ip_startup`, `_ip_start_watching`, `_ip_stop_watching`, `_ip_get_path_for_wd`; event flow via `ip_event_callback`/`ip_event_dispatch`.
- **Dependencies**: `inotify-kernel` watch APIs, `inotify-missing` for disappearance recovery, `inotify-sub` metadata, GLib containers.
- **Integration role**: Core subscription registry and demux layer between raw kernel events and helper callback per sub.
- **Risks**: Mutable `event->mask` in dispatch for hardlink filtering can affect downstream processing; linked-list/hash coordination is complex; symlink/shared-wd cases handled via lists but can be fragile.
- **Study notes**: Supports “hardlinks mode” (direct file watch alongside dir watch) and updates file watches on create/delete/move events.

## FILE: `sources/desktop/glib/gio/inotify/inotify-path.h`
- **Purpose**: Public internal header for path/subscription manager.
- **Important symbols/config**: `_ip_startup`, `_ip_start_watching`, `_ip_stop_watching`, `_ip_get_path_for_wd`.
- **Dependencies**: `inotify-kernel.h`, `inotify-sub.h`.
- **Integration role**: Interface consumed by helper/missing layers.
- **Risks**: Startup ordering must be respected before watch ops.
- **Study notes**: `event_cb` signature includes `file_event` flag, letting upper layer distinguish file-vs-dir-origin handling.

## FILE: `sources/desktop/glib/gio/inotify/inotify-sub.c`
- **Purpose**: Allocation/initialization/free logic for `inotify_sub` subscription objects.
- **Important symbols/config**: `_ih_sub_new` chooses mode: if `filename` argument provided, derives dirname/basename from full path and sets `hardlinks=TRUE`; else uses dirname/basename inputs with trailing-slash normalization and `hardlinks=FALSE`. `_ih_sub_free` releases strings and struct.
- **Dependencies**: GLib string/path utilities.
- **Integration role**: Subscription object factory used by monitor/helper stack.
- **Risks**: Semantics depend on call-site argument conventions (`filename` vs `dirname`/`basename`), easy to misinterpret.
- **Study notes**: `pair_moves` exists in struct but is not set here (left default `FALSE`).

## FILE: `sources/desktop/glib/gio/inotify/inotify-sub.h`
- **Purpose**: Defines `inotify_sub` data model and constructor/destructor declarations.
- **Important symbols/config**: Fields: `dirname`, `filename`, `cancelled`, `user_data`, `pair_moves`, `hardlinks`.
- **Dependencies**: GLib base types.
- **Integration role**: Shared subscription state across helper/path/missing modules.
- **Risks**: Plain struct with mutable fields shared across modules; correctness depends on lock/lifecycle discipline.
- **Study notes**: `user_data` is the bridge back to monitor source/event emission logic.

## FILE: `sources/desktop/glib/gio/inotify/meson.build`
- **Purpose**: Build definition for inotify backend static library used by GIO.
- **Important symbols/config**: `inotify_sources` list; `static_library('inotify', ...)`; optional `libinotify` dep when `file_monitor_backend == 'libinotify-kqueue'`; hidden symbol visibility and PIC enabled.
- **Dependencies**: `gioenumtypes_dep`, `libglib_dep`, `libgobject_dep`, `gmodule_inc_dep`, conditional `libinotify_kqueue_dep`.
- **Integration role**: Assembles all backend components into one library for file-monitor backend selection.
- **Risks**: Backend-specific conditional dependency must match compile-time `FILE_MONITOR_BACKEND_*` macros in C sources.
- **Study notes**: Source order reflects layered architecture: kernel/sub/path/missing/helper/monitor adapter.

