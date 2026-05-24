# Research: sources/desktop/xdg-desktop-portal/src/org.freedesktop.portal.Desktop.service.in

Source group: `group-017756-78d461085e80`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE: `sources/desktop/xdg-desktop-portal/src/global-shortcuts.c`
- **Purpose:** Implements the `org.freedesktop.portal.GlobalShortcuts` portal, brokering app requests (create session, bind/list/configure shortcuts) to backend `org.freedesktop.impl.portal.GlobalShortcuts`.
- **Key symbols/config:** `GlobalShortcuts` (`XdpDbusGlobalShortcutsSkeleton`), `GlobalShortcutsSession` (`XdpSession` subclass with `closed` flag), `quark_request_session`, option filters (`handle_token`, `session_handle_token`, shortcut keys), interface version negotiation (`impl_version`, exported min/max up to 2).
- **Dependencies/integration:** Uses `xdp-request`, `xdp-session`, `xdp-impl-dbus`, `xdp-portal-config`; stores per-request session via qdata; forwards backend signals (`activated`, `deactivated`, `shortcuts-changed`) to app sender over portal bus.
- **Risks/edge cases:** Strong async/lifecycle coupling (request exported state, session qdata handoff); backend failures mapped mostly to generic response `2`; session close behavior depends on callback paths; `configure_shortcuts` unavailable when impl version <2.
- **Study notes:** This file is a standard “portal skeleton + async backend proxy + session lifecycle” pattern to reuse when reading other portals.

### FILE: `sources/desktop/xdg-desktop-portal/src/global-shortcuts.h`
- **Purpose:** Public init entrypoint declaration for global shortcuts portal.
- **Key symbols/config:** `void init_global_shortcuts (XdpContext *context);`.
- **Dependencies/integration:** Consumed by portal startup/registry code; ties module into context export flow.
- **Risks/study notes:** Minimal surface; behavior entirely in `.c`.

### FILE: `sources/desktop/xdg-desktop-portal/src/inhibit.c`
- **Purpose:** Implements inhibit portal (`Inhibit`, `CreateMonitor`, `QueryEndResponse`) and monitor session signal forwarding.
- **Key symbols/config:** Inhibit flag bitmask (`LOGOUT`, `SWITCH`, `SUSPEND`, `IDLE`), permission mapping from permission store, `InhibitSession` with `closed` flag, option validator `validate_reason` (max UTF-8 length 256), portal version set to `3`.
- **Dependencies/integration:** Uses `xdp-permissions` (`INHIBIT_PERMISSION_TABLE/ID`) to clamp requested flags; proxies backend calls via `XdpDbusImplInhibit`; forwards backend `state-changed` to app session.
- **Risks/edge cases:** `handle_inhibit` ignores option-filter errors (`xdp_filter_options(..., NULL, NULL)`), so invalid reason may be silently dropped; several async paths rely on request export state and session stored on `GObject` data.
- **Study notes:** Good example of policy enforcement before backend delegation (`flags &= allowed_permissions`).

### FILE: `sources/desktop/xdg-desktop-portal/src/inhibit.h`
- **Purpose:** Declares inhibit portal initialization.
- **Key symbols/config:** `init_inhibit (XdpContext *context)`.
- **Integration/risk notes:** Thin header; no additional policy surface.

### FILE: `sources/desktop/xdg-desktop-portal/src/input-capture.c`
- **Purpose:** Implements input-capture portal with richer state machine, backend version split (legacy `CreateSession` vs v2 `CreateSession2`+`Start`), and EIS connection handoff.
- **Key symbols/config:** `InputCaptureSessionState` enum (`INIT/STARTED/ENABLED/ACTIVE/DISABLED/CLOSED`), capability validation mask, persistence helpers (`persist_mode`, `restore_token`, restore-data replacement), clipboard-gating helpers, portal version min/max up to `2`.
- **Dependencies/integration:** Heavy use of `xdp-session`, `xdp-session-persistence`, `xdp-request`, backend `XdpDbusImplInputCapture`; forwards backend signals (`Disabled/Activated/Deactivated/ZonesChanged`) with state transitions.
- **Risks/edge cases:** `handle_set_pointer_barriers` contains explicit `FIXME` missing validation for `arg_barriers`/`arg_zone_set`; `pass_signal` assumes `xdp_session_lookup` non-null and dereferences `session->sender` (potential crash if backend emits stale session id); complex state transitions can regress easily.
- **Study notes:** Central file for protocol/version evolution patterns and tokenized session persistence semantics.

### FILE: `sources/desktop/xdg-desktop-portal/src/input-capture.h`
- **Purpose:** Exposes `InputCaptureSession` type-check helpers and clipboard/session helper APIs to other modules.
- **Key symbols/config:** `input_capture_session_get_type`, `INPUT_CAPTURE_SESSION`, `IS_INPUT_CAPTURE_SESSION`, clipboard access helpers, `init_input_capture`.
- **Integration/risk notes:** Manual type helper workaround noted in comment (not using `G_DECLARE_DERIVABLE_TYPE`).

### FILE: `sources/desktop/xdg-desktop-portal/src/location.c`
- **Purpose:** Implements location portal session creation/start and GeoClue client bridging with user permission mediation.
- **Key symbols/config:** `LocationSession` state (`INIT/STARTING/STARTED/CLOSED`), thresholds (`distance/time`), requested accuracy mapping, permission encoding (`accuracy,last_used` in `location/location` store), lockdown gate (`disable_location`), portal version `1`.
- **Dependencies/integration:** Depends on GeoClue (`geoclue.h`, generated `geoclue-dbus`), access portal backend for consent dialog, lockdown backend, permission store read/write, and emits `LocationUpdated` to portal clients.
- **Risks/edge cases:** Contains explicit synchronous blocking calls (`FIXME: ugly and sync`) to system bus/GeoClue and access dialog in worker thread; permission format parsing is brittle (requires at least 2 fields); trust boundary includes persisted accuracy strings.
- **Study notes:** Good example of combining backend consent UI with external system service (GeoClue) and persisted app-scoped policy.

### FILE: `sources/desktop/xdg-desktop-portal/src/location.h`
- **Purpose:** Declares location portal init hook.
- **Key symbols/config:** `init_location (XdpContext *context)`.
- **Integration notes:** Loaded conditionally by build (`have_geoclue` in meson).

### FILE: `sources/desktop/xdg-desktop-portal/src/memory-monitor.c`
- **Purpose:** Exposes memory-pressure warnings through portal signal passthrough.
- **Key symbols/config:** `HAS_MEMORY_MONITOR` compile-time gate (`GLib >= 2.63.3`), `on_low_memory_warning`, portal version `1`.
- **Dependencies/integration:** Uses GLib `GMemoryMonitor` when available; always exports portal interface, but warning source only exists behind version gate.
- **Risks/edge cases:** Behavior differs by GLib version at compile time; on older GLib, portal exists without underlying warning hookup.
- **Study notes:** Minimal adapter module; useful as reference for feature-gated portal implementations.

### FILE: `sources/desktop/xdg-desktop-portal/src/memory-monitor.h`
- **Purpose:** Declares memory monitor portal initializer.
- **Key symbols/config:** `init_memory_monitor (XdpContext *context)`.

### FILE: `sources/desktop/xdg-desktop-portal/src/meson.build`
- **Purpose:** Build graph for `xdg-desktop-portal` executable, generated DBus code, optional features, helper binaries, and service files.
- **Key symbols/config:** `gnome.gdbus_codegen` for portal/host/impl/background/geoclue interfaces; optional sources under `have_geoclue` and `have_gudev`; portal source list includes modules in this work item; installs `xdg-desktop-portal`, validators, rewrite-launchers, and service units.
- **Dependencies/integration:** Core deps (`glib/gio/json-glib/libglnx`), optional `systemd`, `geoclue`, `pipewire`, `gudev`; generated enums/resources/method-info wired into main build.
- **Risks/edge cases:** Feature flags alter compiled portal surface (`location.c` absent without geoclue); dependency mismatches can produce runtime capability gaps despite stable DBus name.

### FILE: `sources/desktop/xdg-desktop-portal/src/network-monitor.c`
- **Purpose:** Implements network monitor portal methods and change signal using GLib network monitor.
- **Key symbols/config:** Method handlers `GetAvailable/GetMetered/GetConnectivity/GetStatus/CanReach`, `on_network_changed`, portal version `3`.
- **Dependencies/integration:** Uses `xdp_app_info_has_network` to deny sandboxed callers lacking network permission; delegates status queries to `GNetworkMonitor`.
- **Risks/edge cases:** Access model intentionally restrictive (“not available inside sandbox” without network permission); async `CanReach` completion ignores errors in `can_reach_finish` (returns boolean fallback).
- **Study notes:** Simple policy+adapter portal pattern with no backend proxy layer.

### FILE: `sources/desktop/xdg-desktop-portal/src/network-monitor.h`
- **Purpose:** Declares network monitor portal initialization.
- **Key symbols/config:** `init_network_monitor (XdpContext *context)`.

### FILE: `sources/desktop/xdg-desktop-portal/src/notification.c`
- **Purpose:** Implements notification portal with strict payload validation/sanitization, fd-based icon/sound handling, backend forwarding, and active-notification tracking.
- **Key symbols/config:** `Notification` object with `impl_version`, `active` hash (`Pair{app_id,id}`), `CallData` async payload carrier; parsers for markup, buttons, priority, icon/sound, display-hints, category; portal version up to `2`.
- **Dependencies/integration:** Uses permission store defaults (`notification` permission auto-set to YES on unset), `xdp_sealed_fd` + `xdp_validate_icon/sound`, backend `XdpDbusImplNotification` (`Add/Remove`, `action-invoked`), `peer-disconnect` cleanup via `XdpContext`.
- **Risks/edge cases:** Parser complexity creates high regression risk; unsupported keys are silently filtered (compatibility-friendly but can hide caller mistakes); async add path returns success to caller before backend completion semantics are fully visible.
- **Study notes:** Most security-sensitive logic here is content/type validation and fd sealing before backend handoff.

### FILE: `sources/desktop/xdg-desktop-portal/src/notification.h`
- **Purpose:** Declares notification portal initializer.
- **Key symbols/config:** `init_notification (XdpContext *context)`.

### FILE: `sources/desktop/xdg-desktop-portal/src/open-uri.c`
- **Purpose:** Implements OpenURI/OpenFile/OpenDirectory/SchemeSupported portal logic, including app-choice policy, permission-store memory, and launcher execution.
- **Key symbols/config:** Permission tuple format (`app_id,count,threshold`, default threshold `3`), chooser skip heuristics (`should_use_default_app`, threshold reuse, `ask`, `always-ask`), lockdown gate (`disable_application_handlers`), portal version `5`.
- **Dependencies/integration:** Integrates with app chooser impl, lockdown impl, permission store, app-info monitor updates, document portal registration for sandboxed file URIs, optional FileManager1 `ShowItems` for directory opening, and activation token propagation.
- **Risks/edge cases:** Large decision tree with many branches (URI vs fd, writable checks, chooser bypass); mixed sync I/O and D-Bus calls in worker thread; permission-store parsing uses `atoi` and permissive defaults; chooser skip can have UX/policy surprises if thresholds misconfigured.
- **Study notes:** Key module for user-facing app-launch behavior; revisit when debugging “wrong app opened” or chooser bypass reports.

### FILE: `sources/desktop/xdg-desktop-portal/src/open-uri.h`
- **Purpose:** Declares open-uri portal initializer.
- **Key symbols/config:** `init_open_uri (XdpContext *context)`.

### FILE: `sources/desktop/xdg-desktop-portal/src/org.freedesktop.GeoClue2.Client.xml`
- **Purpose:** D-Bus introspection spec used to generate GeoClue client proxy bindings.
- **Key symbols/config:** Interface `org.freedesktop.GeoClue2.Client` with properties (`Location`, thresholds, `DesktopId`, `RequestedAccuracyLevel`, `Active`), methods (`Start`, `Stop`), signal (`LocationUpdated(old,new)`).
- **Dependencies/integration:** Consumed by Meson `gdbus_codegen` (`geoclue-dbus`) when `have_geoclue`; `location.c` relies on generated API.
- **Risks/study notes:** Contract stability matters; changes here affect generated symbols and runtime GeoClue interoperability.

### FILE: `sources/desktop/xdg-desktop-portal/src/org.freedesktop.portal.Desktop.service.in`
- **Purpose:** D-Bus service activation template for the desktop portal daemon.
- **Key symbols/config:** `Name=org.freedesktop.portal.Desktop`, `Exec=@libexecdir@/xdg-desktop-portal`, `SystemdService=xdg-desktop-portal.service`, `AssumedAppArmorLabel=unconfined`.
- **Dependencies/integration:** Installed via Meson `configure_file`; ties D-Bus name activation to systemd user unit.
- **Risks/study notes:** Misconfigured install paths/service names here break D-Bus activation even if binary builds successfully.

