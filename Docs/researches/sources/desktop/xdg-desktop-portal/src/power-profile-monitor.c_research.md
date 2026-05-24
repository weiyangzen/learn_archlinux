# Research: sources/desktop/xdg-desktop-portal/src/power-profile-monitor.c

Source group: `group-017757-3421e118825e`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/desktop/xdg-desktop-portal/src/pipewire.c`
- **Purpose:** Wraps PipeWire remote connection lifecycle and integrates PipeWire loop into GLib `GSource`.
- **Important symbols/config:** `PipeWireRemote`, `PipeWireSource`, `ROUNDTRIP_TIMEOUT_SECS`, registry/core listeners, `pipewire_remote_new_sync()`, `pipewire_remote_roundtrip()`.
- **Dependencies:** PipeWire (`pw_*`, `spa_*`), GLib (`GSource`, `GHashTable`, `GError`).
- **Integration role:** Used by portals (notably ScreenCast) to discover node factory, set permissions, and hand out PipeWire FD safely.
- **Risks:** Global one-time `pw_init` flag is not synchronized; timeout-driven loop quit may mask slow backends as failures; error callback path only warns and continues source dispatch.
- **Study notes:** Track `sync_seq`/`core_event_done` flow and timer arming/clearing for roundtrip reliability.

### `sources/desktop/xdg-desktop-portal/src/pipewire.h`
- **Purpose:** Public interface for PipeWire helper layer.
- **Important symbols/config:** `PipeWireRemote`, `PipeWireGlobal`, global add/remove callbacks, `node_factory_id`, `error`.
- **Dependencies:** `gio/gio.h`, `pipewire/pipewire.h`.
- **Integration role:** Shared contract between `pipewire.c` and portal modules needing PipeWire access control.
- **Risks:** Struct fields are fully exposed, so callers can misuse lifecycle/order.
- **Study notes:** `permission_set` exists in `PipeWireGlobal` but is not used in this snippet.

### `sources/desktop/xdg-desktop-portal/src/power-profile-monitor.c`
- **Purpose:** Exports PowerProfileMonitor portal interface and mirrors system power-saver state.
- **Important symbols/config:** `HAS_POWER_PROFILE_MONITOR` (GLib >= 2.69.1), `on_power_saver_enabled_changed()`, portal version `1`.
- **Dependencies:** GLib/GIO, generated D-Bus skeletons, `XdpContext`.
- **Integration role:** Minimal pass-through portal with runtime feature gating by GLib version.
- **Risks:** On older GLib, monitor backend is absent but interface still exported (behavior depends on default property state).
- **Study notes:** Only property propagation logic exists; no request flow.

### `sources/desktop/xdg-desktop-portal/src/power-profile-monitor.h`
- **Purpose:** Declares module init entrypoint.
- **Important symbols/config:** `init_power_profile_monitor(XdpContext*)`.
- **Dependencies:** `xdp-types.h`.
- **Integration role:** Called during portal startup registration.
- **Risks:** None beyond context lifecycle assumptions.
- **Study notes:** Pure glue header.

### `sources/desktop/xdg-desktop-portal/src/print.c`
- **Purpose:** Implements Print portal request flow (`PreparePrint`, `Print`) forwarding to backend impl.
- **Important symbols/config:** option validators (`supported_output_file_formats`), `print_options`, `prepare_print_options`, `response_options`, version `4`.
- **Dependencies:** XDP request/session infra, impl D-Bus proxies, lockdown impl, GLib GVariant/FD passing.
- **Integration role:** Security/policy gate (`disable_printing`) plus argument filtering and async response relay.
- **Risks:** Backend failures degrade to warnings + response code path; correctness depends heavily on `xdp_filter_options` and request export/unexport ordering.
- **Study notes:** Compare `print_done()` vs `prepare_print_done()` for differences in response option filtering.

### `sources/desktop/xdg-desktop-portal/src/print.h`
- **Purpose:** Declares print portal initializer.
- **Important symbols/config:** `init_print(XdpContext*)`.
- **Dependencies:** `xdp-types.h`.
- **Integration role:** Startup hook.
- **Risks:** None local.
- **Study notes:** No API surface beyond init.

### `sources/desktop/xdg-desktop-portal/src/proxy-resolver.c`
- **Purpose:** Exposes proxy lookup portal method.
- **Important symbols/config:** `proxy_resolver_handle_lookup()`, portal version `1`.
- **Dependencies:** `GProxyResolver`, app-info permission check (`xdp_app_info_has_network`).
- **Integration role:** Allows only callers with network permission to resolve proxy for URI.
- **Risks:** Sync lookup on method handler can block; permission model is binary.
- **Study notes:** Error path returns backend `GError` directly to caller.

### `sources/desktop/xdg-desktop-portal/src/proxy-resolver.h`
- **Purpose:** Declares proxy resolver init.
- **Important symbols/config:** `init_proxy_resolver(XdpContext*)`.
- **Dependencies:** `xdp-types.h`.
- **Integration role:** Registration point.
- **Risks/notes:** Minimal header.

### `sources/desktop/xdg-desktop-portal/src/realtime.c`
- **Purpose:** Realtime portal front-end over RealtimeKit for thread priority escalation.
- **Important symbols/config:** RTKit D-Bus constants, `map_pid()`, permission check (`REALTIME_PERMISSION_TABLE/ID`), portal version `1`.
- **Dependencies:** system bus `GDBusProxy`, `xdp-permissions`, PID/TID namespace mapping helpers.
- **Integration role:** Enforces policy + namespace translation, then forwards to RTKit methods asynchronously.
- **Risks:** Incorrect pidns mapping breaks targeting; if RTKit unavailable interface remains exported but always fails.
- **Study notes:** `load_all_properties()` preloads and mirrors RTKit limits into portal properties.

### `sources/desktop/xdg-desktop-portal/src/realtime.h`
- **Purpose:** Declares realtime portal init.
- **Important symbols/config:** `init_realtime(XdpContext*)`.
- **Dependencies:** `xdp-types.h`.
- **Integration role:** Startup export hook.
- **Risks/notes:** None local.

### `sources/desktop/xdg-desktop-portal/src/registry.c`
- **Purpose:** Implements host registry portal for manual host app-id registration.
- **Important symbols/config:** `register_host_app_info_sync()`, sender uniqueness check, host-only guard, portal version `1`.
- **Dependencies:** `XdpAppInfoRegistry`, app-info detection/registration helpers, host D-Bus skeleton.
- **Integration role:** Binds a D-Bus sender to a registered app-id for host-side flows.
- **Risks:** Late registration rejected (`Registered too late`); trust boundary is host-app detection correctness.
- **Study notes:** Exports with `XDP_CONTEXT_EXPORT_FLAGS_HOST_PORTAL` (host-only surface).

### `sources/desktop/xdg-desktop-portal/src/registry.h`
- **Purpose:** Declares host registry init.
- **Important symbols/config:** `init_registry(XdpContext*)`.
- **Dependencies:** `xdp-types.h`.
- **Integration role:** Startup glue.
- **Risks/notes:** Minimal.

### `sources/desktop/xdg-desktop-portal/src/remote-desktop.c`
- **Purpose:** Full RemoteDesktop portal: session lifecycle, device selection, start, input event forwarding, optional EIS connection.
- **Important symbols/config:** `RemoteDesktopSessionState`, `DeviceType` bitmask, state guards (`can_select_*`), option validators (`types`, `restore_token`, `persist_mode`), portal version `2`.
- **Dependencies:** XDP request/session framework, backend impl proxy, ScreenCast stream helpers, session persistence helpers, FD passing for EIS.
- **Integration role:** Coordinates user-approved remote control: backend mediation + per-session policy checks before forwarding notify calls.
- **Risks:** Many stateful paths; race/order bugs around async callbacks and `request->exported` can close sessions unexpectedly; EIS path is single-connect and strict-state.
- **Study notes:** Closely coupled with `screen-cast.c` for source selection and stream geometry checks.

### `sources/desktop/xdg-desktop-portal/src/remote-desktop.h`
- **Purpose:** Exposes `RemoteDesktopSession` type helpers and module API.
- **Important symbols/config:** manual cast/check helpers (`REMOTE_DESKTOP_SESSION`, `IS_REMOTE_DESKTOP_SESSION`), session query/mutation helpers.
- **Dependencies:** `xdp-session.h`, GObject type system.
- **Integration role:** Cross-module bridge (especially ScreenCast calling remote-desktop session helpers).
- **Risks:** Manual type macros instead of generated declaration are easier to misuse.
- **Study notes:** Header defines clipboard capability predicates used by related modules.

### `sources/desktop/xdg-desktop-portal/src/rewrite-launchers.c`
- **Purpose:** Standalone migration utility for dynamic launcher desktop/icon files after Flatpak app-id renames.
- **Important symbols/config:** `find_renamed_app_id()`, `migrate_renamed_app_launchers()`, use of `X-Flatpak-RenamedFrom` and `X-Flatpak`.
- **Dependencies:** `GDesktopAppInfo`, `GKeyFile`, filesystem/symlink operations.
- **Integration role:** Session-start maintenance task, not a D-Bus portal interface.
- **Risks:** Bulk filesystem mutation; partial failures can leave inconsistent launcher/icon/link state.
- **Study notes:** Handles both rewrite and cleanup when parent app is removed.

### `sources/desktop/xdg-desktop-portal/src/screen-cast.c`
- **Purpose:** Implements ScreenCast portal session flow and PipeWire remote opening with scoped permissions.
- **Important symbols/config:** `ScreenCastSessionState`, stream model (`ScreenCastStream`), validators (`types`, `cursor_mode`, persistence fields), portal version `min(impl,6)`.
- **Dependencies:** PipeWire helper, session persistence, backend impl proxy, optional interop with `RemoteDesktopSession`.
- **Integration role:** Main capture path; also supplies stream permissioned PipeWire FD (`OpenPipeWireRemote`) for both screencast and remote-desktop sessions.
- **Risks:** State machine complexity; restore-token rewrite correctness is security-sensitive; permission set to PipeWire (`PW_ID_ANY` deny) is critical.
- **Study notes:** `open_pipewire_screen_cast_remote()` is key for confinement: explicit allowlist + global deny.

### `sources/desktop/xdg-desktop-portal/src/screen-cast.h`
- **Purpose:** Declares stream helpers and module init.
- **Important symbols/config:** `ScreenCastStream`, node id/size accessors, `collect_screen_cast_stream_data()`.
- **Dependencies:** GLib/GIO.
- **Integration role:** Shared with remote-desktop and other components consuming stream metadata.
- **Risks:** Duplicate declaration of `screen_cast_stream_get_size()` suggests header hygiene issue (benign but sloppy).
- **Study notes:** API is intentionally small and data-centric.

### `sources/desktop/xdg-desktop-portal/src/screenshot.c`
- **Purpose:** Screenshot portal handling capture and color pick, with permission UX for non-interactive screenshots.
- **Important symbols/config:** screenshot target enum, option filters (`interactive`, `modal`, `target`), permission table checks, portal version up to `3`.
- **Dependencies:** Access impl (`xdp_dbus_impl_access`), screenshot impl proxy, document portal registration, i18n strings.
- **Integration role:** Mediates user consent/policy, forwards to backend, then rewrites URI for sandbox-safe document access.
- **Risks:** Threaded request handling with request object data keys needs strict discipline; missing/invalid backend options cause soft failure warnings.
- **Study notes:** Non-interactive path can persist permission decision; interactive skips that pre-check.

### `sources/desktop/xdg-desktop-portal/src/screenshot.h`
- **Purpose:** Declares screenshot portal init.
- **Important symbols/config:** `init_screenshot(XdpContext*)`.
- **Dependencies:** `xdp-types.h`.
- **Integration role:** Startup hook.
- **Risks/notes:** Minimal.

### `sources/desktop/xdg-desktop-portal/src/sd-escape.c`
- **Purpose:** Local copy/adaptation of systemd unescape logic for C-style escapes + UTF-8 encoding.
- **Important symbols/config:** `cunescape_one()`, `cunescape_length_with_prefix()`, flags `UNESCAPE_RELAX`, `UNESCAPE_ACCEPT_NUL`.
- **Dependencies:** GLib types/assertions, errno semantics.
- **Integration role:** Utility parsing layer likely reused by config/parsing code elsewhere.
- **Risks:** Parsing edge cases (invalid unicode/octal/hex) are security-relevant; relaxed mode intentionally permits malformed literals.
- **Study notes:** `eight_bit` controls whether output is raw byte vs UTF-8-encoded codepoint.

### `sources/desktop/xdg-desktop-portal/src/sd-escape.h`
- **Purpose:** Public API for escape decoding helpers.
- **Important symbols/config:** `UnescapeFlags` enum, inline wrappers `cunescape_length()`/`cunescape()`.
- **Dependencies:** GLib and `strlen`.
- **Integration role:** Convenience interface for callers needing strict or relaxed decode.
- **Risks/notes:** Caller must free returned buffer and handle negative `gssize` errno-style returns.

### `sources/desktop/xdg-desktop-portal/src/secret.c`
- **Purpose:** Secret portal forwarding `RetrieveSecret` to backend impl with request indirection.
- **Important symbols/config:** allowed option key `token`, async completion `retrieve_secret_done()`, portal version `1`.
- **Dependencies:** impl D-Bus proxy, FD list passing, request export/unexport machinery.
- **Integration role:** Thin mediation layer; backend does heavy lifting.
- **Risks:** Response body intentionally empty in portal reply path here; protocol reliance on fd/request semantics must match backend expectations.
- **Study notes:** Proxy creation is async during init (`init_secret` + callback), unlike many other portals.

### `sources/desktop/xdg-desktop-portal/src/secret.h`
- **Purpose:** Declares secret portal init.
- **Important symbols/config:** `init_secret(XdpContext*, GCancellable*)`.
- **Dependencies:** `xdp-types.h`.
- **Integration role:** Startup registration entry.
- **Risks/notes:** Cancellation-aware init contract.

### `sources/desktop/xdg-desktop-portal/src/settings.c`
- **Purpose:** Settings portal that aggregates one or more backend settings impls.
- **Important symbols/config:** merge logic (`merge_impl_settings`, `merged_to_variant`), handlers `Read`, `ReadOne`, `ReadAll`, portal version `2`.
- **Dependencies:** multiple `XdpDbusImplSettings` proxies, GVariant dictionary merging, setting-changed signal relaying.
- **Integration role:** Provides unified read surface and change notifications across prioritized backends.
- **Risks:** Merge precedence/order is subtle (`ReadAll` iterates reverse index for merge); backend failures are warnings and may produce partial views.
- **Study notes:** `Read`/`ReadOne` stop on first backend success; `ReadAll` composes namespace/key maps.

### `sources/desktop/xdg-desktop-portal/src/settings.h`
- **Purpose:** Declares settings portal init.
- **Important symbols/config:** `init_settings(XdpContext*)`.
- **Dependencies:** `xdp-types.h`.
- **Integration role:** Startup hook.
- **Risks/notes:** None local.

### `sources/desktop/xdg-desktop-portal/src/trash.c`
- **Purpose:** Implements Trash portal file move semantics per freedesktop trash spec, with mount-aware safety checks.
- **Important symbols/config:** mount/trash discovery (`get_mnt`, `get_trash_dir_*`), recursive deletability check, metadata generation (`.trashinfo`), `handle_trash_file()`, portal version `1`.
- **Dependencies:** `libglnx` fd-safe path chasing/statx helpers, GLib unix mount APIs, app-info fd/path mapping.
- **Integration role:** Security-critical host-side filesystem operation exposed to sandboxed apps via FD.
- **Risks:** Complex TOCTOU surface around path re-resolution and rename; cross-mount logic and ownership checks are subtle; behavior depends on mount options (`x-gvfs-trash`/`x-gvfs-notrash`).
- **Study notes:** Strong emphasis on avoiding attacker-controlled symlink traversal and ensuring recoverable restore metadata.

### `sources/desktop/xdg-desktop-portal/src/trash.h`
- **Purpose:** Declares trash portal init.
- **Important symbols/config:** `init_trash(XdpContext*)`.
- **Dependencies:** `xdp-types.h`.
- **Integration role:** Startup export hook.
- **Risks/notes:** Minimal API surface.

