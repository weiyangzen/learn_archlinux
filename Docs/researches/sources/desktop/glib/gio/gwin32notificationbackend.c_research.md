# Research: sources/desktop/glib/gio/gwin32notificationbackend.c

Source group: `group-009782-531df08e5e42`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/desktop/glib/gio/gwin32mount.h`
- **Purpose:** Declares internal Win32 `GMount` implementation type used by GIO’s Windows volume stack.
- **Important symbols/config:** `G_TYPE_WIN32_MOUNT`, cast/check macros, `_g_win32_mount_new()`, `_g_win32_mount_unset_volume()`, `_g_win32_mount_unmounted()`, autoptr cleanup.
- **Dependencies:** `gio/giotypes.h`, `GVolumeMonitor`, `GWin32Volume`, `GObject`.
- **Integration role:** Private glue between `GWin32VolumeMonitor`, `GWin32Volume`, and mount lifecycle handling.
- **Risks:** Internal header (`_g_*` API); callers must respect ownership/lifetime rules not documented here.
- **Study notes:** Pair with `gwin32volumemonitor.c` and the corresponding mount implementation `.c` for behavior details.

## FILE: `sources/desktop/glib/gio/gwin32networkmonitor.c`
- **Purpose:** Implements Windows network reachability backend by tracking routing table changes.
- **Important symbols/config:** `GWin32NetworkMonitor` (`GNetworkMonitorBase` + `GInitable`), `NotifyRouteChange2()`, `GetIpForwardTable2()`, `win_network_monitor_process_table()`, extension point impl `"win32"` priority `20`.
- **Dependencies:** Win32 IP Helper API (`iphlpapi`), GLib main context/sources, `GNetworkMonitorBase`, `GInetAddressMask`.
- **Integration role:** Populates and incrementally updates base network list used by generic GIO network monitoring APIs.
- **Risks:** `PMIB_IPFORWARD_ROW2 route` pointer is forwarded to idle callback (possible lifetime hazard); `GetIpForwardTable2()` result is not freed with `FreeMibTable()`; `route_change_source` is overwritten per event, risking source leaks.
- **Study notes:** Verify callback-thread contract from `NotifyRouteChange2()` docs; inspect `g_network_monitor_base_*` semantics for duplicate/missing network entries.

## FILE: `sources/desktop/glib/gio/gwin32networkmonitor.h`
- **Purpose:** Type declaration for Windows network monitor backend.
- **Important symbols/config:** `G_TYPE_WIN32_NETWORK_MONITOR`, instance/class structs, private pointer, `_g_win32_network_monitor_get_type()`.
- **Dependencies:** `gnetworkmonitorbase.h`.
- **Integration role:** Exposes the backend class to module registration and internal construction.
- **Risks:** No public constructor/API in this header; meant for internal module wiring.
- **Study notes:** Behavior lives almost entirely in `.c`; header is mostly GObject boilerplate.

## FILE: `sources/desktop/glib/gio/gwin32notificationbackend.c`
- **Purpose:** Windows notification backend using `Shell_NotifyIcon` + hidden window/message loop.
- **Important symbols/config:** `GWin32NotificationBackend`; global shared `hwnd` state machine (`HWND_STATE_*`); worker-thread `create_window_worker()`/`destroy_window_worker()`; `dummy_WndProc`; extension point `G_NOTIFICATION_BACKEND_EXTENSION_POINT_NAME`.
- **Dependencies:** Win32 windowing/shell APIs, GLib private worker context (`g_get_worker_context`), `GNotificationBackend`.
- **Integration role:** Provides platform backend for `GNotification` delivery when `"win32"` backend is selected.
- **Risks:** `withdraw_notification()` is a no-op (no dismissal support); complex shared global state across instances; timeout/recovery paths around taskbar readiness are subtle; actions/buttons intentionally unsupported.
- **Study notes:** The custom worker `GSource` pumps Win32 messages in GLib worker context; correctness depends on that source staying active for process lifetime.

## FILE: `sources/desktop/glib/gio/gwin32outputstream.c`
- **Purpose:** Implements `GOutputStream` for writing to Win32 `HANDLE`s (and optionally POSIX fd wrapper).
- **Important symbols/config:** `GWin32OutputStream` properties `handle`, `close-handle`; `write_fn` uses overlapped `WriteFile`; `close_fn` closes fd or handle; `g_win32_output_stream_new_from_fd()`.
- **Dependencies:** Win32 I/O APIs, GLib cancellable/error mapping helpers (`_g_win32_overlap_wait_result`, `g_io_error_from_win32_error`).
- **Integration role:** Bridge layer for Windows-native handles into generic GIO stream APIs.
- **Risks:** Heavy per-write event allocation; partial writes must be handled by callers; lifetime hazards if fd/handle is externally closed while stream is active.
- **Study notes:** Check companion input stream implementation for symmetry and shared async/cancel patterns.

## FILE: `sources/desktop/glib/gio/gwin32outputstream.h`
- **Purpose:** Public-ish Windows-specific API declaration for `GWin32OutputStream`.
- **Important symbols/config:** Type macros, autoptr cleanup, constructor/accessors (`new`, `set/get_close_handle`, `get_handle`).
- **Dependencies:** `<gio/gio.h>`.
- **Integration role:** Exposes Win32 stream adapter to consumers linking `gio-windows-2.0`.
- **Risks:** Windows-only API surface; portability requires abstraction at higher layers.
- **Study notes:** API docs note pkg-config split (`gio-windows-2.0.pc`), relevant for build integration.

## FILE: `sources/desktop/glib/gio/gwin32packageparser.c`
- **Purpose:** Enumerates installed UWP packages and parses `AppxManifest.xml` to extract app/protocol/file-association metadata.
- **Important symbols/config:** `g_win32_package_parser_enum_packages()`; dynamic WinRT/XMllite symbol loading (non-app builds); SAX-like `_xml_sax_state` + `xml_parser_iteration()`; callback-driven early exit.
- **Dependencies:** COM/WinRT (`RoActivateInstance`, `PackageManager` ABI interfaces), `IXmlReader`, filesystem stream wrapper `g_win32_file_sync_stream_new()`, GLib arrays/errors.
- **Integration role:** Internal discovery utility feeding higher-level app info (AUMID, protocol handlers, file type associations).
- **Risks:** Large manual COM/resource lifecycle surface; per-package parse failures are logged but ignored (possible silent coverage gaps); XML namespace/state-machine logic is strict and may miss schema variants.
- **Study notes:** Distinguish behavior under `G_WINAPI_ONLY_APP` vs desktop builds; callback contract determines whether enumeration continues (`exit_early`).

## FILE: `sources/desktop/glib/gio/gwin32packageparser.h`
- **Purpose:** Declares Windows package parser callback API and extension-group data model.
- **Important symbols/config:** `GWin32PackageExtGroup` (`verbs`, `extensions`), `GWin32PackageParserCallback`, `g_win32_package_parser_enum_packages()`.
- **Dependencies:** `<gio/gio.h>`, guarded by `G_PLATFORM_WIN32`.
- **Integration role:** Contract for consumers that want per-application metadata from UWP package manifests.
- **Risks:** Memory ownership of arrays/strings is implicit; callers must follow implementation expectations.
- **Study notes:** Pair with `.c` to confirm whether callback may retain pointers or must copy immediately.

## FILE: `sources/desktop/glib/gio/gwin32registrykey.c`
- **Purpose:** Implements read-only Windows Registry object model, value/subkey iterators, value retrieval helpers, and async watch support.
- **Important symbols/config:** `GWin32RegistryKey` (`GInitable`), iterator boxed types, `g_win32_registry_key_get_value[_w]()`, `MuiRegQueryValueExW()`, watch via `NtNotifyChangeMultipleKeys`, path refresh via `NtQueryKey`.
- **Dependencies:** Win32 registry APIs, ntdll optional functions, GLib atomics/once init/error conversion, UTF-8/UTF-16 conversion.
- **Integration role:** Core Windows registry access utility used by GIO components needing registry-backed discovery/config.
- **Risks:** APC-based watch callback requires alertable thread state; several complex ownership/copy paths are easy to misuse; iterator/cache fields are mutable and not thread-safe.
- **Study notes:** Review iterator copy functions and UTF conversion cache fields carefully; this file mixes API surface, low-level helpers, and watch-state machine in one unit.

## FILE: `sources/desktop/glib/gio/gwin32registrykey.h`
- **Purpose:** Public Windows registry API declarations (key object, iterators, value types, watch flags).
- **Important symbols/config:** `GWin32RegistryValueType`, `GWin32RegistryKeyWatcherFlags`, iterator structs/APIs, value query APIs with optional MUI DLL dirs.
- **Dependencies:** `<gio/gio.h>`, `G_PLATFORM_WIN32` guard.
- **Integration role:** Defines stable consumer-facing contract for registry querying and change monitoring.
- **Risks:** Exposed iterator structs include internal buffers/state; misuse after `*_clear()`/end-of-iteration can break invariants.
- **Study notes:** API versions (`GIO_AVAILABLE_IN_*`) highlight evolution: watch/iterators in 2.46, MUI-aware value APIs in 2.66.

## FILE: `sources/desktop/glib/gio/gwin32sid.c`
- **Purpose:** Utilities to fetch process token SID and convert it to string.
- **Important symbols/config:** `_g_win32_process_get_access_token_sid()`, `_g_win32_sid_to_string()`, `_g_win32_current_process_sid_string()`.
- **Dependencies:** Win32 security/token APIs (`OpenProcessToken`, `GetTokenInformation`, SID helpers), SDDL conversion.
- **Integration role:** Internal identity helper for Windows-specific authorization/session logic in GIO.
- **Risks:** Privilege/access failures on target process IDs; correctness depends on SID validity checks and handle cleanup.
- **Study notes:** Functions are internal (`_g_*`); output ownership is heap-based (`g_free` for SID/string).

## FILE: `sources/desktop/glib/gio/gwin32sid.h`
- **Purpose:** Header for internal SID helper functions.
- **Important symbols/config:** Declarations for SID fetch and SID-string conversion helpers.
- **Dependencies:** `glib.h`, `windows.h`.
- **Integration role:** Shared declaration point for Windows-specific modules needing SID operations.
- **Risks:** Internal API, not stable for external consumers.
- **Study notes:** Minimal surface; implementation details are fully in `.c`.

## FILE: `sources/desktop/glib/gio/gwin32volumemonitor.c`
- **Purpose:** Minimal Windows `GNativeVolumeMonitor` backend mapping drive letters to mounts.
- **Important symbols/config:** `get_viewable_logical_drives()` (honors `NoDrives` policy), `get_mounts()`, extension point impl `"win32"` priority `0`.
- **Dependencies:** Win32 drive/registry APIs, GIO mount monitor interfaces, `_g_win32_mount_new()`.
- **Integration role:** Supplies mount list for Windows in absence of richer volume management implementation.
- **Risks:** Largely static/snapshot behavior; no active `WM_DEVICECHANGE` handling; `get_volumes()` and UUID lookups return `NULL`.
- **Study notes:** Code comments acknowledge incomplete hardware-volume handling; useful baseline but not full parity with Unix backends.

## FILE: `sources/desktop/glib/gio/gwin32volumemonitor.h`
- **Purpose:** Type declarations for Win32 native volume monitor and related forward types.
- **Important symbols/config:** `G_TYPE_WIN32_VOLUME_MONITOR`, `_g_win32_volume_monitor_new()`, lookup by mount path.
- **Dependencies:** `gio/gnativevolumemonitor.h`, forward declarations for `GWin32Mount`/`GWin32Volume`.
- **Integration role:** Internal contract between Win32 volume monitor implementation and other Win32 GIO pieces.
- **Risks:** Mostly private/internal symbols (`_g_*`).
- **Study notes:** Real behavior is in `.c`; header exposes only construction and lookup hooks.

## FILE: `sources/desktop/glib/gio/gzlibcompressor.c`
- **Purpose:** `GConverter` implementation for zlib/gzip/raw compression.
- **Important symbols/config:** `GZlibCompressor` properties `format`, `level`, `file-info`, `os`; `deflateInit[2]`; `deflateSetHeader` for gzip metadata.
- **Dependencies:** zlib, `GFileInfo`, GIO converter/error enums.
- **Integration role:** Backend used by higher-level streams/filters requiring incremental compression.
- **Risks:** Property updates during active conversion are documented as invalid but not hard-enforced; zlib header behavior depends on zlib version (notably older Win32 exports).
- **Study notes:** Newer reproducibility knob: explicit gzip OS code property (`Since 2.86`).

## FILE: `sources/desktop/glib/gio/gzlibcompressor.h`
- **Purpose:** Public API declarations for `GZlibCompressor`.
- **Important symbols/config:** constructor, file-info getters/setters, OS getter/setter, type macros.
- **Dependencies:** `gconverter.h`, `gfileinfo.h`; include-guarded for `<gio/gio.h>` usage.
- **Integration role:** Consumer-facing interface for configurable compression in GIO.
- **Risks:** Callers must honor converter state model (reset before changing metadata).
- **Study notes:** API evolution visible via availability macros (`os` in 2.86).

## FILE: `sources/desktop/glib/gio/gzlibdecompressor.c`
- **Purpose:** `GConverter` implementation for zlib/gzip/raw decompression with optional gzip header metadata extraction.
- **Important symbols/config:** `GZlibDecompressor` property `format` + readable `file-info`; `inflateInit[2]`; `inflateGetHeader` path storing filename/mtime into `GFileInfo`.
- **Dependencies:** zlib, `GFileInfo`, GIO converter/error helpers.
- **Integration role:** Companion to compressor for streaming decompression and metadata propagation.
- **Risks:** Header metadata extraction gated by zlib feature availability on Win32; partial-input semantics require caller to handle `G_IO_ERROR_PARTIAL_INPUT`.
- **Study notes:** `file-info` is populated lazily once gzip header is fully parsed (`gzheader.done` transition).

## FILE: `sources/desktop/glib/gio/gzlibdecompressor.h`
- **Purpose:** Public API declarations for `GZlibDecompressor`.
- **Important symbols/config:** constructor + `get_file_info()`, type macros.
- **Dependencies:** `gconverter.h`, `gfileinfo.h`; restricted include policy.
- **Integration role:** User-facing decompression converter interface in GIO.
- **Risks:** `file-info` may be `NULL` for non-gzip streams or before header completion.
- **Study notes:** Very small surface; most behavior is controlled by converter driving pattern in `.c`.

