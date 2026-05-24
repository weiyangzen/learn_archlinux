# Research: sources/base-system/networkmanager/src/core/org.freedesktop.NetworkManager.conf

Source group: `group-003944-4d8fab8837e1`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE: `sources/base-system/networkmanager/src/core/nm-priv-helper-call.c`
- **Purpose:** Async wrapper to request one privileged Unix FD from `nm-priv-helper` over D-Bus (`GetFD`).
- **Important symbols/config:**
  - `nm_priv_helper_call_get_fd(...)`: public entry; currently asserts only `NM_PRIV_HELPER_GET_FD_TYPE_OVSDB_SOCKET`.
  - `_nm_priv_helper_call_get_fd_cb(...)`: finishes `g_dbus_connection_call_with_unix_fd_list`, validates exactly 1 FD, transfers FD ownership to callback.
  - `_nm_priv_helper_call_get_fd_fail_on_idle(...)`: deferred failure path when no main D-Bus connection; honors cancellation first.
  - 10s D-Bus timeout (`10000` ms).
- **Dependencies:** GLib/GIO D-Bus + `GUnixFDList`, `NM_MAIN_DBUS_CONNECTION_GET`, helper bus/object/interface constants from priv-helper utils.
- **Integration role:** Bridge between core daemon code and privileged helper process for FD handoff without direct privileged operations in core.
- **Risks:** Hard-coded expectation of exactly one FD; unknown `fd_type` rejected by assert; if no D-Bus connection, failure is delayed to idle (ordering-sensitive for callers).
- **Study notes:** Callback contract is ownership-based (`fd_take`), so caller must close FD on success.

### FILE: `sources/base-system/networkmanager/src/core/nm-priv-helper-call.h`
- **Purpose:** Declares the FD retrieval API and callback type for privileged helper calls.
- **Important symbols:**
  - `NMPrivHelperCallGetFDCallback(int fd_take, GError *error, gpointer user_data)`
  - `nm_priv_helper_call_get_fd(...)`
- **Dependencies:** `nm-priv-helper-utils.h` for `NMPrivHelperGetFDType`.
- **Integration role:** Small interface boundary used by core modules needing helper-provided FDs.
- **Risks:** API shape implies async-only flow; misuse possible if caller assumes sync behavior.

### FILE: `sources/base-system/networkmanager/src/core/nm-rfkill-manager.c`
- **Purpose:** Tracks WLAN/WWAN rfkill state via udev, computes effective state, emits change signals.
- **Important symbols/config:**
  - `NMRfkillManagerPrivate`: holds authoritative `rfkill_states[]`, `NMUdevClient`, and killswitch list.
  - `Killswitch` struct: sysfs identity (`name`, `path`), `rtype`, current metadata (`driver`, `platform`).
  - `recheck_killswitches(...)`: polls all rfkill devices and computes final per-type state.
  - `sysfs_state_to_nm_state`: maps kernel values `0/1/2` to soft-blocked/unblocked/hard-blocked.
  - Signal `rfkill-changed` with args `(NMRfkillType, NMRfkillState)`.
- **Dependencies:** `libudev`, NM udev wrapper (`nm_udev_client_*`), intrusive list (`c-list`), GLib object/signals.
- **Integration role:** Supplies radio availability/blocking status to higher-level manager/policy logic and consumers of `NMRadioFlags`.
- **Risks:**
  - Unknown sysfs state logs warning then defaults to unblocked behavior path (optimistic fallback).
  - State precedence relies on enum ordering (`>` comparisons encode severity).
  - Platform override policy may mask non-platform device state by design.
- **Study notes:** On init, it enumerates existing rfkill devices before subscribing to events, then does immediate full recompute.

### FILE: `sources/base-system/networkmanager/src/core/nm-rfkill-manager.h`
- **Purpose:** Public rfkill manager types/API.
- **Important symbols/config:**
  - `NMRfkillState` enum ordering encodes severity (`UNAVAILABLE`..`HARD_BLOCKED`).
  - `NMRfkillType` includes sentinel pattern: `UNKNOWN` last; `MAX = UNKNOWN`.
  - APIs: `nm_rfkill_manager_new`, `nm_rfkill_manager_get_rfkill_state`, `nm_rfkill_type_to_radio_available_flag`, `nm_rfkill_type_to_string`.
  - Signal name macro: `NM_RFKILL_MANAGER_SIGNAL_RFKILL_CHANGED`.
- **Dependencies:** Core daemon types (`NMRadioFlags`, GObject type system).
- **Integration role:** Stable header used by core code that reacts to radio hardware kill state.
- **Risks:** Array sizing depends on sentinel convention; extending enum requires preserving this pattern.

### FILE: `sources/base-system/networkmanager/src/core/nm-session-monitor.c`
- **Purpose:** Session-presence monitor for preferring agents tied to active user sessions (explicitly non-security).
- **Important symbols/config:**
  - Compile-time backend gating:
    - `SESSION_TRACKING_SYSTEMD` / `SESSION_TRACKING_ELOGIND` (mutually exclusive via `#error`)
    - optional `SESSION_TRACKING_CONSOLEKIT`
  - Singleton getter: `NM_DEFINE_SINGLETON_GETTER(...)`.
  - Public query path: `nm_session_monitor_session_exists(self, uid, active)`.
  - Signal `changed` emitted on backend event.
- **Dependencies:** GLib/GObject, optionally `sd-login` (systemd/elogind), optionally GIO file monitor + ConsoleKit DB parser.
- **Integration role:** Central “is user session active/present” probe for daemon components selecting interaction targets.
- **Risks:**
  - If backend unavailable/uninitialized, query returns `FALSE` (may degrade behavior quietly).
  - ConsoleKit cache keys by `uid`; multiple sessions for same UID collapse to last inserted entry.
  - `/run/systemd/seats/` existence gate can disable logind tracking in atypical runtime layouts.
- **Study notes:** `changed` is coarse-grained; consumers should re-query state rather than infer deltas.

### FILE: `sources/base-system/networkmanager/src/core/nm-session-monitor.h`
- **Purpose:** Public interface/macros for session monitor singleton and query API.
- **Important symbols:**
  - Type macros (`NM_TYPE_SESSION_MONITOR`, casts/checks).
  - Signal name macro `NM_SESSION_MONITOR_CHANGED`.
  - `nm_session_monitor_get()` and `nm_session_monitor_session_exists(...)`.
- **Dependencies:** GObject type system and `uid_t` consumer context.
- **Integration role:** Header consumed by modules needing session-awareness checks.
- **Risks:** API intentionally minimal; no backend introspection, so callers cannot distinguish “no session” vs “backend unavailable”.

### FILE: `sources/base-system/networkmanager/src/core/nm-test-utils-core.h`
- **Purpose:** Core test helper header with inline constructors/comparators for platform IP addresses/routes and config objects.
- **Important symbols/config:**
  - Inline builders for `NMPlatformIP4Address`, `NMPlatformIP6Address`, `NMPlatformIP4Route`, `NMPlatformIP6Route` (basic + `_full` variants).
  - Equality helpers `nmtst_platform_ip{4,6}_routes_equal(...)` with optional order-insensitive sort.
  - Conditional blocks keyed by inclusion of internal headers (`__NETWORKMANAGER_PLATFORM_H__`, `__NMP_OBJECT_H__`, `__NETWORKMANAGER_IP4_CONFIG_H__`, `__NETWORKMANAGER_IP6_CONFIG_H__`).
  - Config builders create temp `NMDedupMultiIndex` and pass into `nm_ip{4,6}_config_new`.
- **Dependencies:** Internal NM test/tooling headers, platform route/address compare/to-string functions, GLib assertions/memory helpers.
- **Integration role:** Shared testing ergonomics layer for core unit/integration tests.
- **Risks:**
  - Many builders return pointers to `static` storage; successive calls overwrite prior data and are not thread-safe.
  - Equality helpers call `g_error()` on mismatch (hard-fail behavior, not soft assertion).
- **Study notes:** Useful for compact test setup, but callers must copy objects if they need independent lifetimes.

### FILE: `sources/base-system/networkmanager/src/core/nm-types.h`
- **Purpose:** Core daemon-only type forward declarations and common enums to reduce include coupling.
- **Important symbols/config:**
  - Build guard: only valid when `NETWORKMANAGER_COMPILATION` includes daemon bit.
  - Forward declarations for major core types (`NMManager`, `NMDevice`, `NMRfkillManager`, `NMSessionMonitor`, etc.).
  - Callback typedef `NMManagerDeviceAuthRequestFunc`.
  - Enums: `NMActivationType`, `NMActivationReason`, `NMIPConfigMergeFlags`.
  - `NM_SETTING_CONNECTION_MDNS_UNKNOWN` sentinel value.
- **Dependencies:** Compilation config macros and shared NM headers for enum referenced types.
- **Integration role:** Centralized lightweight type hub used across core to avoid circular includes.
- **Risks:** Forward-declare strategy can hide dependency drift; enum flag width uses `1LL` (expect consumers to handle 64-bit flag constants correctly).

### FILE: `sources/base-system/networkmanager/src/core/org.freedesktop.NetworkManager.conf`
- **Purpose:** D-Bus daemon policy for owning/talking to `org.freedesktop.NetworkManager` and related plugin/service names.
- **Important symbols/config:**
  - `root` policy allows owning NM bus name and broad send permissions, VPN plugin destinations, Firewalld, NM dnsmasq name.
  - `default` policy denies owning/sending by default, then whitelists specific read-only and PolicyKit-mediated interfaces.
  - Explicit denies for root-only members (`SetLogging`, `Sleep`, `LoadConnections`, `ReloadConnections`) under default context.
  - Bus limits: `max_replies_per_connection=1024`, `max_match_rules_per_connection=2048`.
- **Dependencies:** System D-Bus policy engine semantics and NM exported interface taxonomy.
- **Integration role:** Security boundary controlling which clients can invoke which NM APIs on the system bus.
- **Risks:**
  - Static allowlist for VPN plugin bus names requires maintenance when plugins evolve.
  - Policy mismerge/distribution overrides can unintentionally broaden or break access.
- **Study notes:** Comments document historical workaround for broken deny-interface policies; useful when auditing legacy plugin behavior.

