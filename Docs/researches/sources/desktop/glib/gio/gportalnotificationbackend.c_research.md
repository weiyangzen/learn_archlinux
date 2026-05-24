# Research: sources/desktop/glib/gio/gportalnotificationbackend.c

Source group: `group-009770-ddbc25287a8f`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/desktop/glib/gio/gosxappinfo.m`
- **Purpose:** macOS-specific `GAppInfo` implementation (`GOsxAppInfo`) backed by `NSBundle`/LaunchServices, including app metadata lookup and app launching for files/URIs.
- **Important symbols/config:** `GOsxAppInfo` caches `id/name/executable/filename/icon`; `g_osx_app_info_launch_internal()` uses `LSOpenFromURLSpec`; default-handler lookups use LaunchServices (`LSCopy*` APIs); several operations are explicitly unsupported (`set_as_default_for_type`, `get_supported_types`, commandline create).
- **Dependencies:** GLib/GIO core (`GAppInfo`, `GFile`, `GTask`, `GIcon`) plus Cocoa/CoreFoundation/ApplicationServices.
- **Integration role:** platform backend for generic `g_app_info_*_impl` entry points on macOS.
- **Risks:** manual CF/ObjC memory ownership is delicate; some deprecated LaunchServices APIs still used; URL hostname punycode conversion and icon path construction are fragile edge points.
- **Study notes:** compare with Linux/Windows `GAppInfo` backends; verify async launch contract (`launch_uris_async/finish`) and unsupported API behavior expected by callers.

### `sources/desktop/glib/gio/gosxnetworkmonitor.c`
- **Purpose:** macOS `GNetworkMonitor` backend watching route table changes and maintaining reachable networks.
- **Important symbols/config:** `GOsxNetworkMonitor` (`GNetworkMonitorBase` + `GInitable`); PF_ROUTE raw socket; initial snapshot via `sysctl(NET_RT_DUMP)`; updates on `RTM_ADD/RTM_DELETE`; module registered as `"osx"` with priority `20`.
- **Dependencies:** BSD networking headers (`net/route.h`, `sysctl`), GLib main loop/source APIs, `GNetworkMonitorBase`, `GInetAddressMask`.
- **Integration role:** feeds network list changes to `g_network_monitor_base_*`, enabling higher-level “network available/reachable” logic.
- **Risks:** IPv6 intentionally skipped (known behavior compromise); bit-mask logic in `get_last_bit_position()` is subtle; `fcntl` nonblocking/cloexec setup noted as racy workaround.
- **Study notes:** trace how `GNetworkMonitorBase` interprets provided masks; test behavior under route churn, VPN/tunnel interfaces, and IPv6-only environments.

### `sources/desktop/glib/gio/gosxnetworkmonitor.h`
- **Purpose:** type declaration for `GOsxNetworkMonitor`.
- **Important symbols/config:** `G_TYPE_OSX_NETWORK_MONITOR`, `G_DECLARE_FINAL_TYPE(..., GNetworkMonitorBase)`.
- **Dependencies:** `gnetworkmonitorbase.h`.
- **Integration role:** exposes backend type to module/system registration.
- **Risks:** minimal; ABI/type macro consistency matters.
- **Study notes:** check where constructed via extension-point resolution.

### `sources/desktop/glib/gio/goutputstream.c`
- **Purpose:** core `GOutputStream` implementation: sync/async write, vectored write, splice, flush, close, and pending/closed state handling.
- **Important symbols/config:** private flags `closed/pending/closing`; `g_output_stream_set_pending()/clear_pending()` enforce single outstanding op; default async fallbacks use `GTask` threads or pollable fast path; `g_output_stream_internal_close*()` centralizes flush+close semantics.
- **Dependencies:** `GInputStream`, `GCancellable`, `GTask`, `GPollableOutputStream`, i18n/error helpers.
- **Integration role:** foundational behavior inherited by all output streams, including correctness contracts for partial writes, cancellation, and async finish APIs.
- **Risks:** reentrancy/pending-state bugs can deadlock API usage; async wrappers must clear pending exactly once; “buffer must stay valid until callback” is easy for callers to misuse.
- **Study notes:** focus on pending-state lifecycle and close paths; compare `write_all(_async)` and `writev_all(_async)` loop logic for partial-progress guarantees.

### `sources/desktop/glib/gio/goutputstream.h`
- **Purpose:** public API/ABI for `GOutputStream`.
- **Important symbols/config:** class vfunc table (`write_fn`, `flush`, `close_fn`, async variants, `writev*`); availability annotations (`GIO_AVAILABLE_IN_*`); state APIs (`is_closed`, `set_pending`, etc.).
- **Dependencies:** `gio/giotypes.h` and GObject type macros.
- **Integration role:** contract all output stream subclasses and consumers compile against.
- **Risks:** vfunc ABI stability and override requirements are critical.
- **Study notes:** map each public API to implementation path in `goutputstream.c` for subclassing guidance.

### `sources/desktop/glib/gio/gpermission.c`
- **Purpose:** abstract `GPermission` base class representing “allowed/can-acquire/can-release” state and acquire/release operations.
- **Important symbols/config:** private booleans; default acquire/release implementations return `G_IO_ERROR_NOT_SUPPORTED`; `g_permission_impl_update()` updates state with frozen/thawed notify.
- **Dependencies:** GObject properties/signals, `GTask` for async default error path.
- **Integration role:** shared permission model for higher-level components (e.g., settings/policy auth flows).
- **Risks:** subclasses must keep property state coherent with backend reality; async finish assumes `GTask` result type.
- **Study notes:** inspect concrete subclasses to see real acquire/release and when `impl_update()` is invoked.

### `sources/desktop/glib/gio/gpermission.h`
- **Purpose:** public declaration of `GPermission` type and vfunc/API surface.
- **Important symbols/config:** class methods for sync/async acquire/release and finish; `g_permission_impl_update()` marked for implementations.
- **Dependencies:** GIO core type headers.
- **Integration role:** stable interface for permission-aware libraries/apps.
- **Risks:** misuse of `impl_update()` outside implementations can desync semantics.
- **Study notes:** ensure consumers rely on getters/properties/signals, not subclass internals.

### `sources/desktop/glib/gio/gpollableinputstream.c`
- **Purpose:** defines `GPollableInputStream` interface behavior and helper wrappers for nonblocking reads.
- **Important symbols/config:** default `can_poll=TRUE`; default `read_nonblocking` checks `is_readable` then calls underlying sync read; wrapper enforces cancellation and size checks.
- **Dependencies:** `GInputStream`, cancellable/error APIs, `errno` for `EAGAIN` text.
- **Integration role:** bridges GIO streams with poll/select style loops.
- **Risks:** `is_readable` may be optimistic; caller must handle WOULD_BLOCK anyway.
- **Study notes:** verify per-backend overrides for true nonblocking behavior.

### `sources/desktop/glib/gio/gpollableinputstream.h`
- **Purpose:** interface declaration for pollable input streams.
- **Important symbols/config:** vfuncs `can_poll/is_readable/create_source/read_nonblocking`; default behavior notes.
- **Dependencies:** `gio/gio.h`.
- **Integration role:** compile-time contract for implementations and users.
- **Risks:** undefined behavior if used when `can_poll==FALSE`.
- **Study notes:** pair with `gpollableutils.c` helpers for source integration patterns.

### `sources/desktop/glib/gio/gpollableoutputstream.c`
- **Purpose:** defines `GPollableOutputStream` interface behavior including vectored nonblocking writes.
- **Important symbols/config:** default `can_poll=TRUE`; default `write_nonblocking`; default `writev_nonblocking` loops over vectors and maps outcomes to `GPollableReturn`.
- **Dependencies:** `GOutputStream`, cancellable/error APIs, `GPollableReturn`.
- **Integration role:** nonblocking write abstraction used by async fast paths in `goutputstream.c`.
- **Risks:** partial-write semantics + WOULD_BLOCK handling can be subtle for transport protocols requiring exact retry buffers.
- **Study notes:** follow interaction with `g_output_stream_async_write(v)_is_via_threads()` heuristics.

### `sources/desktop/glib/gio/gpollableoutputstream.h`
- **Purpose:** interface declaration for pollable output streams.
- **Important symbols/config:** vfuncs `is_writable/create_source/write_nonblocking/writev_nonblocking`; `GPollableReturn` contract.
- **Dependencies:** `gio/gio.h`.
- **Integration role:** API boundary for poll-driven output implementations.
- **Risks:** incorrect `writev_nonblocking` return/error conventions break callers.
- **Study notes:** confirm implementations never set `error` on WOULD_BLOCK.

### `sources/desktop/glib/gio/gpollableutils.c`
- **Purpose:** shared utilities for pollable streams: source wrappers and blocking/nonblocking helper read/write functions.
- **Important symbols/config:** `g_pollable_source_new(_full)` creates `GSource` dispatching `GPollableSourceFunc`; `g_pollable_stream_read/write/write_all` switch by `blocking` flag.
- **Dependencies:** pollable stream interfaces, cancellable sources, GMainContext.
- **Integration role:** reduces duplicate glue code in stream implementations.
- **Risks:** callers must ensure stream is truly pollable in nonblocking mode; helper loops may spin if backend returns zero writes unexpectedly.
- **Study notes:** inspect users of `g_pollable_source_new_full` for child-source composition patterns.

### `sources/desktop/glib/gio/gpollableutils.h`
- **Purpose:** public declarations for pollable utility helpers.
- **Important symbols/config:** constructors for pollable sources and mixed blocking/nonblocking read/write APIs.
- **Dependencies:** `gio/gio.h`.
- **Integration role:** exposes reusable helper layer to GIO internals/external implementations.
- **Risks:** API misuse when pollability preconditions are ignored.
- **Study notes:** verify which symbols are intended internal-vs-public in build/export maps.

### `sources/desktop/glib/gio/gpollfilemonitor.c`
- **Purpose:** fallback file monitor implementation that polls metadata periodically.
- **Important symbols/config:** `POLL_TIME_SECS=5`; tracks previous `GFileInfo` (`etag` + `size`) to emit CREATED/DELETED/CHANGED and CHANGES_DONE_HINT.
- **Dependencies:** `GFileMonitor`, async `g_file_query_info_async`, main-loop timeouts.
- **Integration role:** fallback when native fs notification backends unavailable.
- **Risks:** coarse 5s polling latency; misses changes if neither etag nor size reflects them; extra I/O overhead on many files.
- **Study notes:** compare with platform-native monitors for event fidelity and power/perf tradeoffs.

### `sources/desktop/glib/gio/gpollfilemonitor.h`
- **Purpose:** declaration for internal `GPollFileMonitor`.
- **Important symbols/config:** `_g_poll_file_monitor_new(GFile*)`, type macros.
- **Dependencies:** `gfilemonitor.h`.
- **Integration role:** internal constructor used by monitor selection logic.
- **Risks:** internal symbol naming (`_g_*`) implies non-public ABI.
- **Study notes:** locate call sites that choose this backend fallback.

### `sources/desktop/glib/gio/gportalnotificationbackend.c`
- **Purpose:** `GNotificationBackend` implementation sending notifications through `xdg-desktop-portal`.
- **Important symbols/config:** extension-point registration `"portal"` priority `110`; support gate `glib_should_use_portal()`; D-Bus calls to `org.freedesktop.portal.Notification` methods `AddNotification`/`RemoveNotification`.
- **Dependencies:** `GDBusConnection`, `GNotification` serialization, portal support helper.
- **Integration role:** notification path for sandboxed/portal-preferred environments.
- **Risks:** fire-and-forget DBus calls ignore result/errors; depends on portal availability and correct app IDs/serialization.
- **Study notes:** compare with other notification backends and backend selection priorities.

### `sources/desktop/glib/gio/gportalsupport.c`
- **Purpose:** determines sandbox/portal behavior and related capabilities (portal use, network availability, dconf access).
- **Important symbols/config:** cached singleton-style state via `g_once_init_enter`; detects Flatpak (`/.flatpak-info`), Snap (`snapctl is-connected`), or unsandboxed env (`GIO_USE_PORTALS=1`).
- **Dependencies:** `glib_get_sandbox_type()`, spawn APIs, keyfile parsing, setuid safety check.
- **Integration role:** shared policy gate used by portal-backed modules.
- **Risks:** Snap checks spawn external process per query (noted inefficiency); environment/config errors can mis-detect capabilities; hardcoded `/usr/bin/snapctl` outside test mode.
- **Study notes:** follow all callers of `glib_should_use_portal()` and capability helpers to understand behavior differences across backends.

### `sources/desktop/glib/gio/gportalsupport.h`
- **Purpose:** declarations for portal/sandbox capability helpers.
- **Important symbols/config:** `glib_should_use_portal()`, `glib_network_available_in_sandbox()`, `glib_has_dconf_access_in_sandbox()`.
- **Dependencies:** GLib base.
- **Integration role:** lightweight shared interface across GIO portal-aware components.
- **Risks:** none beyond semantic coupling to `gportalsupport.c`.
- **Study notes:** treat these as policy functions, not generic environment detection APIs.

### `sources/desktop/glib/gio/gpowerprofilemonitor.c`
- **Purpose:** defines `GPowerProfileMonitor` interface and default instance access API.
- **Important symbols/config:** extension point name `gio-power-profile-monitor`; interface requires `GInitable`; installs readable explicit-notify property `power-saver-enabled`; `dup_default()` uses module default resolver.
- **Dependencies:** GObject interfaces, GIO module extension system.
- **Integration role:** common API for “power saver mode” signals across platform backends.
- **Risks:** behavior depends heavily on whichever backend wins extension resolution.
- **Study notes:** inspect provider priorities (`dbus`, `portal`, others) to understand effective runtime source.

### `sources/desktop/glib/gio/gpowerprofilemonitor.h`
- **Purpose:** public interface declaration for power-profile monitoring.
- **Important symbols/config:** `G_DECLARE_INTERFACE`, extension-point constant, getters `dup_default()` and `get_power_saver_enabled()`.
- **Dependencies:** `gio/giotypes.h`.
- **Integration role:** stable API consumed by applications/components adapting behavior for low-power mode.
- **Risks:** none in header; semantics rely on backend notifying property changes.
- **Study notes:** check docs for expected signal usage (`notify::power-saver-enabled`).

### `sources/desktop/glib/gio/gpowerprofilemonitordbus.c`
- **Purpose:** DBus backend for `GPowerProfileMonitor`, watching `org.freedesktop.UPower.PowerProfiles` on system bus.
- **Important symbols/config:** extension `"dbus"` priority `30`; `g_bus_watch_name()` lifecycle; cached `ActiveProfile` -> boolean `power_saver_enabled`; property notify on changes.
- **Dependencies:** `GDBusProxy`, name watching, `GInitable`.
- **Integration role:** primary non-portal backend in typical desktop Linux environments with `power-profiles-daemon`.
- **Risks:** service absent/failing keeps default `FALSE`; async proxy creation races with startup are handled but may delay initial state.
- **Study notes:** compare with portal backend priority/selection and fallback behavior when daemon appears/disappears.

### `sources/desktop/glib/gio/gpowerprofilemonitordbus.h`
- **Purpose:** type declaration for DBus power profile monitor backend.
- **Important symbols/config:** `G_DECLARE_FINAL_TYPE(..., GObject)`.
- **Dependencies:** `glib-object.h`.
- **Integration role:** enables module registration/type construction.
- **Risks:** minimal.
- **Study notes:** backend details are entirely in `.c`.

### `sources/desktop/glib/gio/gpowerprofilemonitorportal.c`
- **Purpose:** portal backend for `GPowerProfileMonitor`, reading `org.freedesktop.portal.PowerProfileMonitor` on session bus.
- **Important symbols/config:** extension `"portal"` priority `40` (higher than DBus backend); init fails unless `glib_should_use_portal()`; tracks `power-saver-enabled` DBus property and emits notify.
- **Dependencies:** portal policy helper, `GDBusProxy`, `GInitable`.
- **Integration role:** preferred backend in portal/sandbox-oriented setups.
- **Risks:** hard failure when portal missing/no owner; backend choice priority means portal path can override native DBus backend where enabled.
- **Study notes:** verify backend resolution order and environment gating to predict which monitor is active.

### `sources/desktop/glib/gio/gpowerprofilemonitorportal.h`
- **Purpose:** type declaration for portal power profile monitor backend.
- **Important symbols/config:** `G_DECLARE_FINAL_TYPE(..., GObject)`.
- **Dependencies:** `glib-object.h`.
- **Integration role:** registration/type visibility for portal backend module.
- **Risks:** minimal.
- **Study notes:** no additional API beyond backend type identity.

