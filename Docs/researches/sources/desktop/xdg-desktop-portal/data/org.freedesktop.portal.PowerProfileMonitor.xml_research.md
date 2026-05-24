# Research: sources/desktop/xdg-desktop-portal/data/org.freedesktop.portal.PowerProfileMonitor.xml

Source group: `group-017744-a17b38a74690`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/desktop/xdg-desktop-portal/data/org.freedesktop.portal.InputCapture.xml`
- **Purpose:** Session-based portal for controlled input capture (enable/active states split; compositor controls activation and device scope).
- **Important symbols/config:** `CreateSession` (deprecated), `CreateSession2`, `Start`, `GetZones`, `SetPointerBarriers`, `Enable/Disable/Release`, `ConnectToEIS`; signals `Activated/Deactivated/Disabled/ZonesChanged`; `SupportedCapabilities` bitmask (`KEYBOARD=1`, `POINTER=2`, `TOUCHSCREEN=4`), `version`.
- **Dependencies:** Shared `Request` and `Session` objects; compositor policy; transport delegated to **libei/EIS**; optional Clipboard portal integration after `Start`.
- **Integration role:** App flow is create/start session -> connect EIS -> fetch zones -> set barriers with matching `zone_set` -> enable capture -> track activation IDs/signals.
- **Risks:** High async complexity (signals may arrive after disable/release), `zone_set`/`activation_id` wraparound, barrier geometry constraints, stale zone data causing barrier failures, one-shot restore token semantics.
- **Study notes:** Model as a strict state machine; key invariants are current `zone_set`, latest `activation_id`, and EIS connection-before-enable.

## `sources/desktop/xdg-desktop-portal/data/org.freedesktop.portal.Location.xml`
- **Purpose:** Basic location session portal for sandboxed apps (v1).
- **Important symbols/config:** `CreateSession` options `distance-threshold`, `time-threshold`, `accuracy` (`NONE..EXACT`); `Start`; `LocationUpdated` signal with `Latitude/Longitude/Altitude/Accuracy/Speed/Heading/Timestamp`; `version`.
- **Dependencies:** `Session` and `Request` lifecycles; parent-window mediated start/consent flow.
- **Integration role:** Long-lived location stream once session starts; updates delivered via signal, not polling.
- **Risks:** One-start-per-session rule; varying data availability/precision; location privacy and consent handling.
- **Study notes:** Treat location fields as optional-by-update and design fallback behavior for sparse updates.

## `sources/desktop/xdg-desktop-portal/data/org.freedesktop.portal.MemoryMonitor.xml`
- **Purpose:** Broadcast low-memory pressure info to sandboxed apps (non-interactive portal-like interface).
- **Important symbols/config:** `LowMemoryWarning(level: y 0..255)` signal; `version`.
- **Dependencies:** Intended library consumer path via GLib `GMemoryMonitor`; external level semantics from low-memory-monitor spec.
- **Integration role:** System pressure signal hook for cache shedding / workload throttling.
- **Risks:** Misinterpreting severity mapping; overreaction to transient spikes.
- **Study notes:** Define app-specific thresholds and idempotent memory-reduction responses.

## `sources/desktop/xdg-desktop-portal/data/org.freedesktop.portal.NetworkMonitor.xml`
- **Purpose:** Exposes network availability/metering/connectivity state (v3).
- **Important symbols/config:** `changed` signal; methods `GetAvailable`, `GetMetered`, `GetConnectivity`, `GetStatus` (batched), `CanReach(host,port)`; `version`.
- **Dependencies:** GLib `GNetworkMonitor`-style integration.
- **Integration role:** Connectivity policy input (sync methods + change notifications).
- **Risks:** Race/staleness if calling multiple getters instead of `GetStatus`; `CanReach` is advisory belief, not guaranteed reachability.
- **Study notes:** Prefer `GetStatus` on refresh paths; keep retry/backoff policy independent from this signal source.

## `sources/desktop/xdg-desktop-portal/data/org.freedesktop.portal.Notification.xml`
- **Purpose:** Send/withdraw desktop notifications from sandboxed apps; supports action callbacks and activation.
- **Important symbols/config:** `AddNotification`, `RemoveNotification`, `ActionInvoked`; `SupportedOptions`; rich payload keys (`title/body/markup-body/icon/sound/buttons/category/display-hint/priority/default-action`), `version=2`.
- **Dependencies:** `org.freedesktop.Application` activation for `app.*` actions; XDG activation token plumbing; FD passing for icon/sound media.
- **Integration role:** Durable user-facing notifications that can outlive process lifetime.
- **Risks:** Complex payload validation (icon/sound formats, mutually exclusive display hints), backend-specific category/purpose support, action parameter ordering expectations.
- **Study notes:** Gate advanced features on `SupportedOptions`; ensure action handlers tolerate optional/extended parameters.

## `sources/desktop/xdg-desktop-portal/data/org.freedesktop.portal.OpenURI.xml`
- **Purpose:** User-mediated opening of URIs/files/directories (v5).
- **Important symbols/config:** `OpenURI`, `OpenFile` (v2), `OpenDirectory` (v3), `SchemeSupported` (v5); options include `ask`, `writable`, `activation_token`; `version`.
- **Dependencies:** `Request` flow; document portal semantics for writable grants; `org.freedesktop.FileManager1.ShowItems` fallback path for directory opening.
- **Integration role:** Safe handoff from sandbox to host/default apps.
- **Risks:** `file://` explicitly unsupported in `OpenURI`; writable only effective under specific sandbox/document-export conditions; scheme capability varies by backend.
- **Study notes:** Call `SchemeSupported` for nonstandard schemes and pick method (`OpenFile` vs `OpenURI`) by resource type.

## `sources/desktop/xdg-desktop-portal/data/org.freedesktop.portal.PowerProfileMonitor.xml`
- **Purpose:** Read-only system power-saver mode exposure (v1).
- **Important symbols/config:** Property `power-saver-enabled` + `version`.
- **Dependencies:** Typically consumed via GLib `GPowerProfileMonitor`.
- **Integration role:** Runtime tuning signal (quality/performance tradeoffs).
- **Risks:** Treating it as hard policy instead of preference.
- **Study notes:** Use as hint for adaptive behavior, not as sole gating condition.

## `sources/desktop/xdg-desktop-portal/data/org.freedesktop.portal.Print.xml`
- **Purpose:** Printing workflow portal with optional two-step prepare+print flow (v4).
- **Important symbols/config:** `PreparePrint`, `Print`; many settings/page-setup keys; options include `supported_output_file_formats`, `has_current_page`, `has_selected_pages`; token reuse between calls; `version`.
- **Dependencies:** `Request` interaction; Unix FD for document input; toolkit wrappers (e.g., GtkPrintOperation) expected.
- **Integration role:** User-authorized print settings negotiation and execution from sandbox.
- **Risks:** Large option surface and stringly-typed settings; token lifetime unspecified by backend; 0-based page ranges can cause UI/app mismatch.
- **Study notes:** Normalize/validate print option maps centrally and preserve returned settings for deterministic reprints.

## `sources/desktop/xdg-desktop-portal/data/org.freedesktop.portal.ProxyResolver.xml`
- **Purpose:** Resolve proxy chain for destination URI (v1).
- **Important symbols/config:** `Lookup(uri) -> proxies[]`; proxy URI formats include `http/rtsp/socks/...` and `direct://`; `version`.
- **Dependencies:** GLib `GProxyResolver`-style consumers.
- **Integration role:** Network stack proxy bootstrap for sandboxed apps.
- **Risks:** Parser mistakes for proxy URI grammar and credentials; assuming single proxy instead of ordered list/fallback chain.
- **Study notes:** Preserve list ordering and handle `direct://` as valid terminal case.

## `sources/desktop/xdg-desktop-portal/data/org.freedesktop.portal.Realtime.xml`
- **Purpose:** Sandbox-safe proxy to realtime scheduling controls with PID namespace mapping.
- **Important symbols/config:** `MakeThreadRealtimeWithPID(process,thread,priority)`, `MakeThreadHighPriorityWithPID(...)`; limits via `MaxRealtimePriority`, `MinNiceLevel`, `RTTimeUSecMax`; `version`.
- **Dependencies:** RealtimeKit policy/limits (portal does not bypass rtkit restrictions).
- **Integration role:** Controlled path for latency-sensitive threads in sandboxed apps.
- **Risks:** Priority misuse can starve system; namespace PID mapping errors if app assumptions differ.
- **Study notes:** Query limits before requests and degrade gracefully on denied elevation.

## `sources/desktop/xdg-desktop-portal/data/org.freedesktop.portal.RemoteDesktop.xml`
- **Purpose:** Remote-control session portal, optionally combined with screen content and clipboard (v2).
- **Important symbols/config:** `CreateSession`, `SelectDevices`, `Start`, legacy `Notify*` input methods, `ConnectToEIS` (v2), `AvailableDeviceTypes`; restore/persist token support.
- **Dependencies:** Shared `Session/Request`; ScreenCast + Clipboard integration; PipeWire streams; libei/EIS transport (preferred once connected).
- **Integration role:** Central orchestrator for remote control permissions and input/event injection.
- **Risks:** Typed compatibility quirk (`session_handle` documented as object path but returned as `s` in response dict), mutual exclusivity of Notify* vs EIS event path after connection, one-start/selection constraints.
- **Study notes:** Prefer EIS path for modern clients; model capability gating (`KEYBOARD/POINTER/TOUCHSCREEN`) strictly from start results.

## `sources/desktop/xdg-desktop-portal/data/org.freedesktop.portal.Request.xml`
- **Purpose:** Shared async request object for portal interactions.
- **Important symbols/config:** Method `Close`; signal `Response(response, results)` with status codes `0/1/2`; handle path scheme `/request/SENDER/TOKEN`.
- **Dependencies:** Used across most portal methods returning request handles.
- **Integration role:** Canonical completion/cancel channel for user-mediated operations.
- **Risks:** Subscription race if handle prediction/verification is ignored; token collisions if non-unique `handle_token`.
- **Study notes:** Pre-subscribe using predicted handle pattern and verify returned path for backward compatibility.

## `sources/desktop/xdg-desktop-portal/data/org.freedesktop.portal.ScreenCast.xml`
- **Purpose:** Screen capture session portal (v6), including source selection and PipeWire handoff.
- **Important symbols/config:** `CreateSession`, `SelectSources`, `Start`, `OpenPipeWireRemote`; properties `AvailableSourceTypes`, `AvailableCursorModes`; stream metadata includes `id`, `position`, `size`, `source_type`, `mapping_id`, `pipewire-serial`.
- **Dependencies:** `Session/Request`; PipeWire remote FD; RemoteDesktop interop via `mapping_id`; restore/persist tokens.
- **Integration role:** Permissioned stream source selection and stream descriptor delivery for capture clients.
- **Risks:** Node ID reuse (v6 warns deprecated for targeting); invalid source/cursor choices can close session; one-time source selection/start semantics.
- **Study notes:** Prefer `pipewire-serial` + `PW_KEY_TARGET_OBJECT`; treat `streams` as dynamic and resilient to hotplug/suspend cycles.

## `sources/desktop/xdg-desktop-portal/data/org.freedesktop.portal.Screenshot.xml`
- **Purpose:** Screenshot and pixel color pick portal (v3).
- **Important symbols/config:** Methods `Screenshot`, `PickColor`; options `interactive` (v2), `target` (v3 single value, not bitmask); property `AvailableTargets`; `version`.
- **Dependencies:** `Request` async response; possible Documents portal exposure for returned screenshot URI.
- **Integration role:** User-mediated still capture and color sampling from sandbox.
- **Risks:** Misusing `target` as bitmask; expecting deterministic UI behavior across backends.
- **Study notes:** Probe `AvailableTargets` before requesting non-default target modes.

## `sources/desktop/xdg-desktop-portal/data/org.freedesktop.portal.Secret.xml`
- **Purpose:** Retrieve per-application master secret via FD transport (v1).
- **Important symbols/config:** `RetrieveSecret(fd, options)` with optional returned/round-tripped `token`; `org.gtk.GDBus.C.UnixFD=true`; `version`.
- **Dependencies:** `Request` completion path; backend keyring-like storage keyed by app ID.
- **Integration role:** Root secret material for app-side encryption/KDF workflows.
- **Risks:** Secret format/length opaque (must KDF if needed), token lifecycle assumptions, FD handling hygiene.
- **Study notes:** Treat secret as binary key material, never as user data; design key-rotation/retrieval fallback around token hints.

## `sources/desktop/xdg-desktop-portal/data/org.freedesktop.portal.Session.xml`
- **Purpose:** Shared long-lived session object contract across multiple portals.
- **Important symbols/config:** Method `Close`; signal `Closed(details)`; handle path `/session/SENDER/TOKEN`; `version`.
- **Dependencies:** Producer interfaces (ScreenCast, RemoteDesktop, Location, InputCapture, Usb, etc.) define session semantics and `details`.
- **Integration role:** Common lifecycle and cleanup primitive for portal sessions.
- **Risks:** Assuming `Close` is always allowed/meaningful identically across portals; missing `Closed` handling on forced backend closure or DBus disconnect.
- **Study notes:** Centralize session bookkeeping and auto-close on app shutdown.

## `sources/desktop/xdg-desktop-portal/data/org.freedesktop.portal.Settings.xml`
- **Purpose:** Read-only host setting bridge for toolkit-relevant standardized keys (v2).
- **Important symbols/config:** `ReadAll(namespaces)`, deprecated `Read`, `ReadOne`, `SettingChanged`; standardized appearance keys (`color-scheme`, `accent-color`, `contrast`, `reduced-motion`); `version`.
- **Dependencies:** Toolkit style systems (XSettings-like use cases).
- **Integration role:** System preference sync channel into sandbox UI stacks.
- **Risks:** Deprecated `Read` double-variant quirk; unknown key values must map to safe defaults.
- **Study notes:** Prefer `ReadOne`/`ReadAll`; normalize unknown enum values to “no preference”.

## `sources/desktop/xdg-desktop-portal/data/org.freedesktop.portal.Trash.xml`
- **Purpose:** Send file to trash via FD (v1).
- **Important symbols/config:** `TrashFile(fd) -> result` where `0` fail, `1` success, future values possible; `version`.
- **Dependencies:** Unix FD passing; caller needs read/write-open capability.
- **Integration role:** Safe deletion UX path from sandbox without direct filesystem policy bypass.
- **Risks:** Treating non-1 results as hard unknown errors without forward compatibility.
- **Study notes:** Implement result handling as success=1, failure=0, unknown=>graceful fallback/log.

## `sources/desktop/xdg-desktop-portal/data/org.freedesktop.portal.Usb.xml`
- **Purpose:** USB monitoring and gated acquisition portal (v1).
- **Important symbols/config:** `CreateSession`, `EnumerateDevices`, `AcquireDevices`, `FinishAcquireDevices`, `ReleaseDevices`; signal `DeviceEvents`; device/result dict keys (`readable`, `writable`, `device-file`, `properties`, `fd`, `error`).
- **Dependencies:** `Session` for event stream; `Request` for acquire authorization; udev property exposure; Unix FD transfer.
- **Integration role:** Capability-limited USB discovery plus explicit per-device open/release lifecycle.
- **Risks:** Multi-step acquire protocol (`FinishAcquireDevices` may require repeated calls until `finished=true`), revocable FDs at any time, partial success across requested devices.
- **Study notes:** Build robust per-device state machine and always release unneeded devices promptly.

## `sources/desktop/xdg-desktop-portal/data/org.freedesktop.portal.Wallpaper.xml`
- **Purpose:** User-mediated wallpaper setting from URI or local file FD (v1).
- **Important symbols/config:** `SetWallpaperURI`, `SetWallpaperFile`; options `show-preview`, `set-on` (`background|lockscreen|both`); `version`.
- **Dependencies:** `Request` lifecycle; Unix FD for local file path.
- **Integration role:** Host desktop personalization action exposed to sandbox apps.
- **Risks:** `file:` URI not supported in `SetWallpaperURI`; backend may override preview behavior.
- **Study notes:** Choose URI vs FD method by source type and validate `set-on` choices conservatively.

