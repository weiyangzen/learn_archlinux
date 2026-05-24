# Research: sources/desktop/glib/gio/gnextstepsettingsbackend.m

Source group: `group-009769-224c10c5e2e7`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/desktop/glib/gio/gnetworkaddress.c`
- **Purpose:** Implements `GNetworkAddress` (`GSocketConnectable`) for hostname/IP+port parsing, DNS resolution, and socket-address enumeration.
- **Key symbols/config:** `HAPPY_EYEBALLS_RESOLUTION_DELAY_MS` (50ms), cached addresses in `priv->cached_sockaddrs`, resolver serial tracking via `g_resolver_get_serial()`, async dual-stack state machine (`RESOLVE_STATE_*`).
- **Dependencies/integration:** Uses `GResolver`, `GInetSocketAddress`, `GTask`, `GProxyAddressEnumerator`; consumed by `GSocketClient` and other connectable users.
- **Risks/study notes:** Cache can become stale if object is long-lived; resolver serial mitigates config reload only. Happy-Eyeballs ordering/interleaving logic is complex and worth focused tests (IPv4-only/IPv6-only/error races).

### `sources/desktop/glib/gio/gnetworkaddress.h`
- **Purpose:** Public API/type declarations for `GNetworkAddress`.
- **Key symbols/config:** Constructors (`new`, `new_loopback`, `parse`, `parse_uri`) and getters (`hostname`, `port`, `scheme`).
- **Dependencies/integration:** Public `gio.h` surface; guarded to prevent direct non-gio include.
- **Risks/study notes:** ABI/version annotations (`GIO_AVAILABLE_IN_*`) define compatibility promises.

### `sources/desktop/glib/gio/gnetworking.c`
- **Purpose:** Platform networking bootstrap + helper service-name resolution.
- **Key symbols/config:** `g_networking_init()` (Windows `WSAStartup` once), `g_getservbyname_ntohs()` wrapper with optional `getservbyname_r`.
- **Dependencies/integration:** Internal helper used by parsing/service fallback paths (`gnetworkaddress`, `gnetworkservice`).
- **Risks/study notes:** Service-name lookup depends on system service DB (`/etc/services`-style environment), which may be sparse or inconsistent.

### `sources/desktop/glib/gio/gnetworking.h.in`
- **Purpose:** Platform abstraction header template for networking includes and compatibility macros.
- **Key symbols/config:** Windows vs POSIX include split; fallback macros (`T_SRV`, `_PATH_RESCONF`, `CMSG_LEN`, `CMSG_SPACE`).
- **Dependencies/integration:** Generated into `gnetworking.h`; foundational include for low-level networking code.
- **Risks/study notes:** Portability-critical; macro behavior can affect ancillary data handling on older systems.

### `sources/desktop/glib/gio/gnetworkingprivate.h`
- **Purpose:** Internal networking declarations.
- **Key symbols/config:** `g_resolver_get_serial()`, wrapped `g_socket()`, `g_getservbyname_ntohs()`.
- **Dependencies/integration:** Shared internal contract across networking-related GIO modules.
- **Risks/study notes:** Internal-only APIs; behavior changes ripple across multiple transport/monitor components.

### `sources/desktop/glib/gio/gnetworkmonitor.c`
- **Purpose:** Defines `GNetworkMonitor` interface, default singleton loading, and default async wrapper behavior.
- **Key symbols/config:** `g_network_monitor_get_default()`, `network-changed` signal, readable properties (`network-available`, `network-metered`, `connectivity`).
- **Dependencies/integration:** Loads backend via extension point `gio-network-monitor`; uses `GInitable` prerequisite.
- **Risks/study notes:** API distinguishes “route availability” vs true Internet reachability; callers should use `can_reach*` for host-level checks.

### `sources/desktop/glib/gio/gnetworkmonitor.h`
- **Purpose:** Public interface declaration for network monitoring.
- **Key symbols/config:** `G_NETWORK_MONITOR_EXTENSION_POINT_NAME`, vfuncs `can_reach`, `can_reach_async`, `can_reach_finish`.
- **Dependencies/integration:** Implemented by base/netlink/NM/portal backends.
- **Risks/study notes:** Interface contracts require backends to keep property semantics consistent across platforms.

### `sources/desktop/glib/gio/gnetworkmonitorbase.c`
- **Purpose:** Generic `GNetworkMonitor` implementation using a set of reachable network masks.
- **Key symbols/config:** Tracks `networks` hash, default-route flags, coalesced signal emission via idle source (`G_PRIORITY_HIGH_IDLE`), sync/async `can_reach`.
- **Dependencies/integration:** Base class for netlink and portal implementations; exposes protected network add/remove/set APIs.
- **Risks/study notes:** Reachability is route-mask based, not active probing; may over/under-approximate real-world access. Signal coalescing can hide rapid transient changes.

### `sources/desktop/glib/gio/gnetworkmonitorbase.h`
- **Purpose:** Type + protected API for monitor base class.
- **Key symbols/config:** `g_network_monitor_base_add_network/remove_network/set_networks`.
- **Dependencies/integration:** Used by concrete monitor backends to feed route data.
- **Risks/study notes:** Protected API is central to backend correctness; misuse can desync default-route state.

### `sources/desktop/glib/gio/gnetworkmonitornetlink.c`
- **Purpose:** Netlink-based backend that tracks route changes from kernel messages.
- **Key symbols/config:** Netlink socket (`NETLINK_ROUTE`), route dump request (`RTM_GETROUTE`), incremental add/remove + periodic re-dump.
- **Dependencies/integration:** Subclass of `GNetworkMonitorBase`; extension point implementation name `netlink` priority 20.
- **Risks/study notes:** Parsing raw netlink is sensitive to message shape/privilege/OS differences; includes source PID check and passcred hardening. FreeBSD jail workaround adds synthetic default route.

### `sources/desktop/glib/gio/gnetworkmonitornetlink.h`
- **Purpose:** Internal type declaration for netlink monitor backend.
- **Key symbols/config:** `GNetworkMonitorNetlink` subclass of `GNetworkMonitorBase`.
- **Dependencies/integration:** Consumed by NM backend inheritance chain.
- **Risks/study notes:** Internal header; ABI flexibility depends on keeping it non-public.

### `sources/desktop/glib/gio/gnetworkmonitornm.c`
- **Purpose:** NetworkManager-enhanced backend (D-Bus) layered on netlink base.
- **Key symbols/config:** Maps NM `State/Connectivity/Metered` to `GNetworkConnectivity` and availability/metered properties; listens to `g-properties-changed`.
- **Dependencies/integration:** Subclass of `GNetworkMonitorNetlink`; extension point `networkmanager` priority 30.
- **Risks/study notes:** Requires running NM and sufficient property support; otherwise init fails and fallback backend selection should occur.

### `sources/desktop/glib/gio/gnetworkmonitornm.h`
- **Purpose:** Internal type declaration for NM monitor backend.
- **Key symbols/config:** `GNetworkMonitorNM` subtype macros + `GInitable` iface helper macro.
- **Dependencies/integration:** Bridges NM-specific implementation into extension system.
- **Risks/study notes:** Header is thin; behavior is entirely in `.c` implementation.

### `sources/desktop/glib/gio/gnetworkmonitorportal.c`
- **Purpose:** Portal-based network monitor for sandboxed/desktop-portal contexts.
- **Key symbols/config:** Talks to `org.freedesktop.portal.NetworkMonitor`; supports multiple portal API versions (`GetStatus` fallback to `Get*`/properties).
- **Dependencies/integration:** Subclass of `GNetworkMonitorBase`; extension point name `portal` priority 40.
- **Risks/study notes:** Behavior depends on portal availability and sandbox detection (`glib_should_use_portal`, `glib_network_available_in_sandbox`). Mixed version fallbacks add compatibility complexity.

### `sources/desktop/glib/gio/gnetworkmonitorportal.h`
- **Purpose:** Internal type declaration for portal monitor backend.
- **Key symbols/config:** `GNetworkMonitorPortal` subtype + `GInitable` helper macro.
- **Dependencies/integration:** Paired with portal implementation file.
- **Risks/study notes:** Minimal header, but subtype choice affects backend ranking/selection behavior.

### `sources/desktop/glib/gio/gnetworkservice.c`
- **Purpose:** Implements `GNetworkService` (`GSocketConnectable`) for SRV lookup + address enumeration with proxy support.
- **Key symbols/config:** SRV resolution via `g_resolver_lookup_service*`, fallback via `g_getservbyname_ntohs`, per-target delegation to `GNetworkAddress`.
- **Dependencies/integration:** Uses `GSrvTarget`, `GResolver`, `GSocketAddressEnumerator`; integrates with proxy enumeration path.
- **Risks/study notes:** Notable code smell: class init installs `"scheme"` property using `PROP_DOMAIN` ID (likely typo). Sync and async construction paths differ (sync uses URI/scheme+ASCII conversion; async path is simpler), which may cause behavioral drift.

### `sources/desktop/glib/gio/gnetworkservice.h`
- **Purpose:** Public API/type declarations for `GNetworkService`.
- **Key symbols/config:** Constructor + getters + `set_scheme()`.
- **Dependencies/integration:** Public connectable API for SRV-driven client connections.
- **Risks/study notes:** Scheme semantics matter for proxy resolution; ensure callers set scheme when service name is not desired as proxy scheme.

### `sources/desktop/glib/gio/gnextstepsettingsbackend.m`
- **Purpose:** NextStep/macOS Objective-C `GSettingsBackend` using `NSUserDefaults`.
- **Key symbols/config:** Variant<->Foundation object conversion helpers, mutex-protected access, writable permission always true.
- **Dependencies/integration:** Registers `G_SETTINGS_BACKEND_EXTENSION_POINT_NAME` implementation `"nextstep"` priority 90.
- **Risks/study notes:** Complex recursive type conversion (`a{s*}`, arrays) is error-prone; unsupported variant shapes fall back to serialized text blobs (`NSData`), which may reduce fidelity.

### `sources/desktop/glib/gio/gnotification-private.h`
- **Purpose:** Private accessor/serialization API for `GNotification`.
- **Key symbols/config:** Getters for title/body/icon/category/priority/buttons/default action; `g_notification_serialize()`.
- **Dependencies/integration:** Used by notification backends to transform public object into transport payload.
- **Risks/study notes:** Private header indicates backend coupling to internal object layout/semantics.

### `sources/desktop/glib/gio/gnotification.c`
- **Purpose:** `GNotification` object implementation and serialization.
- **Key symbols/config:** Button list (`GPtrArray` of private `Button`), default action + optional target, priority/category/icon fields, `a{sv}` serialization format.
- **Dependencies/integration:** Uses action parsing (`g_action_parse_detailed_name`), icon serialization, consumed by backend send path.
- **Risks/study notes:** API/docs mismatch: `set_body` docs allow nullable but function asserts non-NULL. Actions not prefixed `app.` only warn (not fail), so runtime behavior may still break later.

### `sources/desktop/glib/gio/gnotification.h`
- **Purpose:** Public API for constructing and configuring notifications.
- **Key symbols/config:** Title/body/icon/category/priority setters, default action and button APIs, deprecated `set_urgent`.
- **Dependencies/integration:** Client-side API used with `GApplication.send_notification`.
- **Risks/study notes:** Action APIs require valid action names and typically `app.` scope for reliable activation across app restarts.

### `sources/desktop/glib/gio/gnotificationbackend.c`
- **Purpose:** Base backend object and default backend factory for notification delivery.
- **Key symbols/config:** `g_notification_backend_new_default()` selects module via extension point + `is_supported` vfunc offset.
- **Dependencies/integration:** Holds weak application pointer + optional DBus connection ref; dispatches send/withdraw through vfuncs.
- **Risks/study notes:** Lifetime assumptions are explicit (no app ref to avoid cycles); backend implementations must honor that contract.

### `sources/desktop/glib/gio/gnotificationbackend.h`
- **Purpose:** Internal backend class contract.
- **Key symbols/config:** Extension point name `gnotification-backend`; vfuncs `is_supported`, `send_notification`, `withdraw_notification`.
- **Dependencies/integration:** Implemented by platform-specific notification modules.
- **Risks/study notes:** Missing/incorrect backend implementation directly impacts notification availability on a platform.

### `sources/desktop/glib/gio/gnullsettingsbackend.c`
- **Purpose:** Read-only null `GSettingsBackend` where everything remains default.
- **Key symbols/config:** Always returns no value on read, denies writes, `get_writable = FALSE`, permission `FALSE`.
- **Dependencies/integration:** Registers as settings backend implementation `"null"` priority 10.
- **Risks/study notes:** Useful safe fallback; callers must handle write failures cleanly.

### `sources/desktop/glib/gio/gopenuriportal.c`
- **Purpose:** Opens files/URIs via `org.freedesktop.portal.OpenURI` (sync + async).
- **Key symbols/config:** Native files use FD passing (`GUnixFDList`), non-native use URI string; async path tracks `Request::Response` handle token.
- **Dependencies/integration:** Uses generated `xdp-dbus` proxy types and GTask-based completion.
- **Risks/study notes:** Multi-step async handle substitution logic is subtle. Error prefixing is applied late in sync path and should be reviewed for edge behavior.

### `sources/desktop/glib/gio/gopenuriportal.h`
- **Purpose:** Internal declarations for OpenURI portal helpers.
- **Key symbols/config:** Sync/async open-file APIs + finish function.
- **Dependencies/integration:** Used by higher-level launch/open logic in sandboxed setups.
- **Risks/study notes:** Include guard appears incomplete (`#ifndef` without matching `#define`), which can allow accidental double inclusion.

### `sources/desktop/glib/gio/gosxappinfo.h`
- **Purpose:** Public-ish macOS app-info type declarations.
- **Key symbols/config:** `GOsxAppInfo` type, `get_filename()`, `get_all_for_scheme()`.
- **Dependencies/integration:** Supports app discovery/association on macOS.
- **Risks/study notes:** Header only; behavior and filtering logic live in implementation not included here, so scheme-resolution details remain to inspect.

