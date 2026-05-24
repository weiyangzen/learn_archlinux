# Research: sources/desktop/xdg-desktop-portal/src/xdp-session-persistence.c

Source group: `group-017759-2ab70fda39e0`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/desktop/xdg-desktop-portal/src/xdp-portal-config.c`
- **Purpose:** Loads portal backend descriptors (`*.portal`) and preference configs (`portals.conf` / `${desktop}-portals.conf`), then resolves which backend should serve a given portal interface.
- **Important symbols/configuration:** `XdpPortalConfig`, `XdpImplConfig`, `PortalConfig`, `PortalInterface`; env vars `XDG_CURRENT_DESKTOP`, `XDG_DESKTOP_PORTAL_DIR`; legacy key `UseIn`; special portal selectors `"*"`, `"none"`.
- **Dependencies:** GLib/GIO (`GKeyFile`, `GPtrArray`, `GHashTable`, `GFileEnumerator`, D-Bus name/interface validators), constants from `xdp-types.h`, verbosity from `XdpContext`.
- **Integration role:** Central backend selection policy engine used by portal method handlers to map interface names to implementation bus names.
- **Risks:** Precedence rules are complex (multiple dirs, desktop-specific + default + legacy + gtk fallback), so regressions can silently alter backend choice; accepts invalid config files with warnings in some paths; implicit fallback behavior may mask misconfiguration.
- **Study notes:** Sorting by desktop `UseIn` happens early; explicit `portals.conf` is preferred and deprecation warning is emitted for `UseIn`.

## FILE: `sources/desktop/xdg-desktop-portal/src/xdp-portal-config.h`
- **Purpose:** Public API/types for portal backend discovery and selection.
- **Important symbols/configuration:** `XdpImplConfig` (`source`, `dbus_name`, `interfaces`, `use_in`), `xdp_portal_config_new`, `xdp_portal_config_find`, `xdp_portal_config_find_all`.
- **Dependencies:** `glib-object.h`, `xdp-types.h` forward types.
- **Integration role:** Contract consumed by higher-level portal modules that need selected backend(s).
- **Risks:** Callers receive internal config pointers; lifecycle assumptions matter (owned by `XdpPortalConfig`).

## FILE: `sources/desktop/xdg-desktop-portal/src/xdp-request.c`
- **Purpose:** Implements request object lifecycle for per-call portal requests (`/request/...`), including authorization, export/unexport, close handling, and response signal fan-out.
- **Important symbols/configuration:** `xdp_request_init_invocation`, `xdp_request_handle_close`, `get_token`, `request_authorize_callback`, `on_peer_disconnect`, `xdp_request_set_impl_request`.
- **Dependencies:** Generated D-Bus skeleton/proxy types, `xdp-method-info` for locating options argument index, `xdp-utils` token validation, `XdpContext` object-path claiming.
- **Integration role:** Bridge between frontend portal caller and backend impl request object; enforces sender ownership and cleans up on caller disconnect.
- **Risks:** Token extraction depends on `xdp_method_info_find`; missing method metadata falls back to default token `"t"`; synchronous close to impl can fail and propagate errors; manual ref/unref around export/unexport must stay balanced.
- **Study notes:** Emits `org.freedesktop.portal.Request::Response` to all skeleton connections but targeted to original sender.

## FILE: `sources/desktop/xdg-desktop-portal/src/xdp-request.h`
- **Purpose:** Struct and API definition for request objects.
- **Important symbols/configuration:** `XdpRequest` fields (`exported`, `id`, `sender`, `mutex`, `app_info`, `context`, `impl_request`), `REQUEST_AUTOLOCK`.
- **Dependencies:** `xdp-app-info.h`, generated dbus headers, utility macros.
- **Integration role:** Shared internal type used by portal method handlers to persist per-invocation state.
- **Risks:** Struct is exposed internally; direct field use across modules increases coupling.

## FILE: `sources/desktop/xdg-desktop-portal/src/xdp-sealed-fd.c`
- **Purpose:** Wraps immutable memfd payloads as `XdpSealedFd` for safe transfer/validation of binary assets.
- **Important symbols/configuration:** `REQUIRED_SEALS` (`F_SEAL_GROW|F_SEAL_WRITE|F_SEAL_SHRINK`), constructors from existing memfd/bytes/handle, converters `to_handle`/`get_bytes`.
- **Dependencies:** Linux memfd/seals syscalls (`memfd_create`, `fcntl` seals, `mmap`), `GUnixFDList`, GLib object lifecycle.
- **Integration role:** Security boundary helper for passing file-backed blobs over D-Bus without allowing mutation.
- **Risks:** Linux-specific behavior; fails if fd isn’t sealable or already improperly sealed (`F_SEAL_SEAL` without required flags); careful error-path fd ownership is required.
- **Study notes:** `xdp_sealed_fd_to_handle` encodes as `(sv)` with key `"file-descriptor"` + handle index.

## FILE: `sources/desktop/xdg-desktop-portal/src/xdp-sealed-fd.h`
- **Purpose:** Public API for sealed-fd object creation, duplication, serialization, and byte extraction.
- **Important symbols/configuration:** `XdpSealedFd` GType and constructor/accessor functions.
- **Dependencies:** `gio/gio.h` for `GVariant` and `GUnixFDList`.
- **Integration role:** Used by validation/util modules and portal code that transports binary payloads.
- **Risks:** Callers must respect ownership/lifetime of returned raw fds.

## FILE: `sources/desktop/xdg-desktop-portal/src/xdp-session-persistence.c`
- **Purpose:** Implements session restore-token mechanics: swap tokens/data, store transient in-memory data, and persistent data in permission store.
- **Important symbols/configuration:** `XdpSessionPersistenceMode`, `RESTORE_DATA_TYPE "(suv)"`, transient map key format `"sender/token"`, persistent storage via permission-store table.
- **Dependencies:** `XdpSession`, permission store D-Bus API (`xdp_get_permission_store` calls), GLib variant builders/hash tables/mutex.
- **Integration role:** Enables portal sessions to survive restarts/reconnections with controlled restore permissions.
- **Risks:** Global transient table lifetime and peer-disconnect cleanup correctness are critical; variant format mismatch causes drop with warning; persistence mode clamping (`MIN`) can unexpectedly downgrade impl-requested mode.
- **Study notes:** On token consumption, data is immediately deleted from transient/persistent storage as safety measure before re-saving on close.

## FILE: `sources/desktop/xdg-desktop-portal/src/xdp-session-persistence.h`
- **Purpose:** API for persistence mode validation and restore token/data transformations.
- **Important symbols/configuration:** enum values `NONE`, `TRANSIENT`, `PERSISTENT`; replace/save/get/delete functions.
- **Dependencies:** `xdp-session.h`.
- **Integration role:** Interface used by specific portal session implementations.
- **Risks:** API is pointer-heavy (`GVariant**`, `char**`), so misuse can cause leaks or stale pointers.

## FILE: `sources/desktop/xdg-desktop-portal/src/xdp-session.c`
- **Purpose:** Core D-Bus session object implementation: creation, registration, authorization, export, close semantics, impl-session coupling, and disconnect handling.
- **Important symbols/configuration:** global `sessions` hash table; `xdp_session_initable_init`; `xdp_session_close`; lookup helpers (`from_request`, `from_app_info`, `lookup`); properties for sender/app/token/connection/impl bus.
- **Dependencies:** GObject + GInitable, generated session skeleton/proxy, `XdpContext` object-path claim/unclaim, `xdp-utils` token validation.
- **Integration role:** Shared base for portal features that open long-lived sessions (e.g., screencast/remote desktop style flows).
- **Risks:** Refcount choreography is delicate (`export` refs, `close` unrefs, mutex macros); stale entries in global table would be severe; synchronous impl close can block/fail.
- **Study notes:** Session handle path format mirrors request style: `/org/freedesktop/portal/desktop/session/<sender>/<token>[/rand]`.

## FILE: `sources/desktop/xdg-desktop-portal/src/xdp-session.h`
- **Purpose:** Session struct/class definition and core API.
- **Important symbols/configuration:** `XdpSession` fields (`closed`, `exported`, ids/sender/connections/impl_session), virtual `close` method, lock macros `SESSION_AUTOLOCK*`.
- **Dependencies:** D-Bus generated headers, request/types headers.
- **Integration role:** Base type extended/used by portal-specific session implementations.
- **Risks:** Manual inline cast helpers instead of full `G_DECLARE_DERIVABLE_TYPE` increase boilerplate and consistency burden.

## FILE: `sources/desktop/xdg-desktop-portal/src/xdp-types.h`
- **Purpose:** Central constants/types header for D-Bus names/paths, portal interface strings, and permission table identifiers.
- **Important symbols/configuration:** `DESKTOP_DBUS_*`, `DESKTOP_DBUS_IMPL_IFACE`, per-portal iface macros (e.g., `SCREEN_CAST_DBUS_IFACE`) and permission table/id macros.
- **Dependencies:** `gio/gio.h`.
- **Integration role:** Shared vocabulary across the entire daemon and backend selection logic.
- **Risks:** Macro drift or typo impacts many modules at compile/runtime; this file is high blast-radius.

## FILE: `sources/desktop/xdg-desktop-portal/src/xdp-usb-query.c`
- **Purpose:** Parses USB query expression strings into structured rule sets.
- **Important symbols/configuration:** parsers for `all`, `cls`, `dev`, `vnd`; query separator `"+"`; rule separator `":"`; hex validator `xdp_validate_hex_uint16`.
- **Dependencies:** GLib string utilities, stdint parsing.
- **Integration role:** Input normalization layer for USB portal permission/query logic.
- **Risks:** `xdp_usb_rule_from_string()` returns `FALSE` in a pointer-returning function on parse error path (works as `NULL` but semantically sloppy); accepts only positive hex (`0` rejected), which may or may not align with spec expectations.
- **Study notes:** `cls` supports wildcard subclass `*`; parser bounds number of split components to `<=3`.

## FILE: `sources/desktop/xdg-desktop-portal/src/xdp-usb-query.h`
- **Purpose:** Type definitions and parser API for USB query/rule representation.
- **Important symbols/configuration:** `UsbRuleType`, `UsbDeviceClassType`, `XdpUsbRule`, `XdpUsbQueryType`, `XdpUsbQuery`, cleanup macro.
- **Dependencies:** GLib + stdint.
- **Integration role:** Shared contract for consumers that evaluate USB allow/deny/filter policies.
- **Risks:** No explicit versioning/ABI padding in structs; direct field access couples callers to layout.

## FILE: `sources/desktop/xdg-desktop-portal/src/xdp-utils.c`
- **Purpose:** Large utility module: D-Bus peer tracking, PID/PIDFD credential mapping, option filtering/validation, path/app-id/token helpers, subprocess helpers, icon/sound validator integration, fd-list helpers.
- **Important symbols/configuration:** `xdp_connection_get_pidfd_sync`, `xdp_filter_options`, `xdg_desktop_portal_error_quark`, `xdp_validate_icon`, `xdp_validate_sound`, pid mapping (`xdp_map_pids*`), `xdp_get_portal_call_fd`, `xdp_copy_fd_to_lists`; env overrides `XDP_VALIDATE_ICON*`, `XDP_VALIDATE_SOUND*`.
- **Dependencies:** GLib/GIO, JSON-GLib include, Linux `/proc`, pidfd/ioctl APIs, external validator executables in `LIBEXECDIR`.
- **Integration role:** Foundational plumbing used by many portal endpoints for security checks, process attribution, input sanitation, and external tool invocation.
- **Risks:** Linux/kernel feature variability (pidfd/ioctl paths) with fallback complexity; `/proc` parsing is fragile to format quirks; external validator absence causes hard rejection by design; spawning sync loop can block.
- **Study notes:** `xdp_filter_options` validates both presence/type and optional per-key validators while preserving only supported keys.

## FILE: `sources/desktop/xdg-desktop-portal/src/xdp-utils.h`
- **Purpose:** Public utility API declarations, shared enums, helper macros, and inline fd-list index check.
- **Important symbols/configuration:** error enum/quark, `XdpOptionKey` validation contract, process/fd mapping APIs, quoting/spawn helpers, icon/sound validation APIs.
- **Dependencies:** POSIX headers + GIO/GLib + `xdp-sealed-fd.h` + `xdp-types.h`.
- **Integration role:** Cross-module toolbox header used pervasively across portal components.
- **Risks:** Very broad surface area; changes here ripple widely and can cause ABI/API breakage if not managed carefully.

