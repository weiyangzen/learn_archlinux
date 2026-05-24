# Research: sources/base-system/networkmanager/src/libnm-client-impl/nm-vpn-service-plugin.c

Source group: `group-004004-aa5e815fa88c`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/base-system/networkmanager/src/libnm-client-impl/nm-remote-connection.c`

- **Purpose**: Client-side `NMRemoteConnection` object for NetworkManager Settings.Connection D-Bus objects; wraps update/save/delete/get-secrets operations and tracks metadata (`unsaved`, `flags`, `filename`, `version_id`, `visible`).
- **Important symbols/configuration**:
  - Async/sync API pairs: `nm_remote_connection_update2*`, `commit_changes*`, `save*`, `delete*`, `get_secrets*`.
  - Uses D-Bus method `Update2` with `NMSettingsUpdate2Flags` (`TO_DISK` vs `IN_MEMORY`).
  - Private state: `get_settings_cancellable`, `visible`, `is_initialized`.
  - Readiness gate: `is_ready()` returns false until initial settings fetch is committed.
  - D-Bus property mapping via `_nml_dbus_meta_iface_nm_settings_connection` (`Filename`, `Flags`, `Unsaved`, `VersionId`).
- **Dependencies**: `NMObject`, `NMConnection` interface, `_nm_client_dbus_call*` helpers, variant helpers, settings parsing/replacement (`_nm_connection_replace_settings`).
- **Integration role**: Core libnm bridge between local connection object cache and remote settings service; propagates property changes and object-changed notifications through NMClient.
- **Risks**:
  - Blocking calls (`*_sync`) can desync with NMClient cache ordering (explicitly warned in docs).
  - `visible=false` means object exists but operations are expected to fail.
  - Update/get-secrets require strict variant signatures; caller misuse can fail at runtime.
- **Study notes**:
  - Distinguish `commit_changes_async()` (full local object serialization) vs `update2()` (caller-supplied settings/args).
  - `_nm_remote_settings_get_settings_commit()` is where “visible” is inferred from parse success.

---

## `sources/base-system/networkmanager/src/libnm-client-impl/nm-secret-agent-old.c`

- **Purpose**: Legacy abstract secret agent server object exporting `org.freedesktop.NetworkManager.SecretAgent` on D-Bus, handling registration lifecycle and forwarding secret requests to subclass virtual methods.
- **Important symbols/configuration**:
  - D-Bus methods served: `GetSecrets`, `CancelGetSecrets`, `SaveSecrets`, `DeleteSecrets`.
  - Request tracking struct `GetSecretsInfo` + list `gsi_lst_head` for cancellation/dedup by `(connection_path, setting_name)`.
  - Registration state machine: `_register_state_change*`, `name_owner_curr/next`, `registered_against_server`, retry timer/cancellable.
  - Security gate: validates D-Bus name owner UID via `GetConnectionUnixUser`; accepts root on system bus (or user owner on session bus).
  - Public control surface: `nm_secret_agent_old_enable()` plus deprecated register/unregister sync APIs.
  - Init paths: both `GInitable` sync and `GAsyncInitable` async, with explicit main-context/dbus-context handling.
- **Dependencies**: GLib D-Bus (`GDBusConnection`, invocations), NM helper types (`NMLInitData`, `nm_dbus_connection_*`, list utilities), `NMConnection` parsing from D-Bus dict.
- **Integration role**: Receives secret management RPCs from NM daemon and delegates real secret storage/retrieval to plugin subclasses via virtual functions (`get_secrets`, `cancel_get_secrets`, `save_secrets`, `delete_secrets`).
- **Risks**:
  - Complex re-entrant registration state machine is race-prone if modified without preserving ordering/recursion guards.
  - Pending register tasks and cancellation callbacks must stay consistent with list ownership.
  - Destroyed/defunct instance should not be reused; lifecycle misuse can trigger asserts.
- **Study notes**:
  - `is_registered` is weaker than “can handle request”; code intentionally accepts requests once peer is authenticated even before register call fully succeeds.
  - `validate_identifier()` is intentionally partial (`FIXME`), so caller-side sanity still matters.

---

## `sources/base-system/networkmanager/src/libnm-client-impl/nm-vpn-connection.c`

- **Purpose**: `NMVpnConnection` object representing an active VPN connection state in libnm.
- **Important symbols/configuration**:
  - Properties: `vpn-state`, `banner`.
  - Signal: deprecated-style `vpn-state-changed(state, reason)` emitted from queued notify event.
  - Internal updater: `_nm_vpn_connection_state_changed_commit(self, state, reason)`.
  - D-Bus property mapping: `Banner`, `VpnState`.
- **Dependencies**: Inherits `NMActiveConnection`; uses NMClient notify/event queue and D-Bus meta property mapping.
- **Integration role**: Maintains cached VPN state from daemon and exposes both property and signal-level change notification to consumers.
- **Risks**:
  - `reason` is signal-only cache, not exposed as a property (called out by TODOs), so consumers relying only on GObject props miss reason changes.
- **Study notes**:
  - Emission path intentionally queues after property notifications (`PRIO_GPROP + 1`) for ordering consistency.

---

## `sources/base-system/networkmanager/src/libnm-client-impl/nm-vpn-editor.c`

- **Purpose**: Minimal `NMVpnEditor` interface definition for VPN UI/editor plugins.
- **Important symbols/configuration**:
  - Interface signal: `changed`.
  - Methods: `nm_vpn_editor_get_widget()`, `nm_vpn_editor_update_connection()`.
- **Dependencies**: GObject interface mechanics; `NMConnection` for update callback contract.
- **Integration role**: Common abstraction for VPN plugin editors to expose UI object and write settings back into connections.
- **Risks**:
  - No local fallback/default implementation; interface implementers must provide vfuncs correctly.
- **Study notes**:
  - `get_widget()` returns `GObject*` (not specific widget class), so consumer usually needs agreed concrete type conventions externally.

---

## `sources/base-system/networkmanager/src/libnm-client-impl/nm-vpn-plugin-old.c`

- **Purpose**: Deprecated pre-1.2 VPN plugin base class with D-Bus skeleton and old signal/flow model.
- **Important symbols/configuration**:
  - State machine: `NMVpnServiceState` with connect/disconnect flow and timers (`connect_timer`, `quit_timer`, `fail_stop_id`).
  - D-Bus methods bound: `Connect`, `ConnectInteractive`, `NeedSecrets`, `NewSecrets`, `Disconnect`, config setters.
  - Compatibility behavior: merges generic config keys into `ip4-config` for older daemons.
  - Global process behavior: static `active_plugins` + SIGINT/SIGTERM handlers emit `quit`.
- **Dependencies**: D-Bus skeleton (`nmdbus_vpn_plugin_skeleton_new()`), connection parsing, GLib signals/timers.
- **Integration role**: Legacy adapter for old VPN plugin implementations; bridges NM daemon RPCs to subclass virtual methods and emits plugin lifecycle/config signals.
- **Risks**:
  - Legacy/deprecated API surface with compatibility branches increases behavioral edge cases.
  - Global signal handling and global plugin list can be fragile in multi-instance/process-embedding scenarios.
  - Some ownership patterns are older style; careful ref/unref discipline needed when extending.
- **Study notes**:
  - Compare with `nm-vpn-service-plugin.c` to understand migration deltas (`shutdown`, peer watch, flush semantics, emission to D-Bus).

---

## `sources/base-system/networkmanager/src/libnm-client-impl/nm-vpn-service-plugin.c`

- **Purpose**: Current VPN service plugin base class (replacement for `nm-vpn-plugin-old`) for daemon-facing VPN helper processes.
- **Important symbols/configuration**:
  - Similar connect/secrets/state model as old class, with added modern behavior:
    - `nm_vpn_service_plugin_shutdown()`.
    - Optional peer tracking via construct-only `watch-peer` (`dbus_watch_peer`, `peer_watch_id`).
    - D-Bus signal emission mirrored from internal signals (`state_changed`, `config`, `ip4`, `ip6`, `failure`, etc.).
  - Utilities: `nm_vpn_service_plugin_read_vpn_details()` parser for key/value stream format, `nm_vpn_service_plugin_get_secret_flags()`.
  - Config/IP merge compatibility retained for old NM daemons.
- **Dependencies**: GLib D-Bus, NM introspection skeleton, secret utils (`nm_free_secret`), polling/read syscalls for stdin protocol parser.
- **Integration role**: Main abstraction used by VPN plugins to integrate with NM over D-Bus while handling lifecycle, timeouts, state reporting, and secret workflows.
- **Risks**:
  - Stream parser accepts continuation lines and has large-line cutoff; malformed input can silently fail (`success` false).
  - Peer-watch path can force early disconnect on caller disappearance; plugin logic must tolerate abrupt teardown.
  - Duplicate responsibility (local signals + D-Bus emits) requires consistency when modifying state transitions.
- **Study notes**:
  - `RequestName` happens after skeleton export in this version (inverse of old file), relevant when reasoning about startup race windows.
  - On STOPPED with `watch-peer=true`, plugin flushes and quits immediately instead of delayed quit timer.

---

## `sources/base-system/networkmanager/src/libnm-client-impl/nm-wifi-p2p-peer.c`

- **Purpose**: `NMWifiP2PPeer` model object for Wi-Fi Direct peer discovery data and connection compatibility checks.
- **Important symbols/configuration**:
  - Read-only properties: flags, identity fields, `WfdIEs`, hardware address, signal strength, last seen.
  - Connection validators:
    - `nm_wifi_p2p_peer_connection_valid()`: ensures connection has `NMSettingWifiP2P`, correct connection type, and peer address match.
    - `nm_wifi_p2p_peer_filter_connections()`: filters array with above predicate.
  - D-Bus mapping for `org.freedesktop.NetworkManager.WifiP2PPeer` properties; ignores `Groups`.
- **Dependencies**: `NMConnection`, `NMSettingConnection`, `NMSettingWifiP2P`, `NMObject` meta-property sync.
- **Integration role**: Exposes peer discovery details from NM daemon and helps clients pick applicable saved profiles for activation.
- **Risks**:
  - Validation currently strict on exact HW address; no fuzzy/alternate identity matching.
  - `wfd_ies` returns `NULL` for empty bytes, so callers must handle both `NULL` and empty semantics.
- **Study notes**:
  - `last_seen` is boot-time seconds with `-1` sentinel; not wall-clock.

---

## `sources/base-system/networkmanager/src/libnm-client-impl/nm-wimax-nsp.c`

- **Purpose**: Stub/deprecated `NMWimaxNsp` type kept for ABI/API compatibility after WiMAX removal.
- **Important symbols/configuration**:
  - Public getters and helpers all `g_return_val_if_reached(...)`.
  - Class still installs read-only properties (`name`, `signal-quality`, `network-type`) but runtime behavior is intentionally unreachable.
- **Dependencies**: Minimal `NMObject` inheritance and GObject property registration.
- **Integration role**: Compatibility placeholder only; functional WiMAX support removed.
- **Risks**:
  - Any runtime use indicates dead code path or outdated consumer expectations.
- **Study notes**:
  - Deprecation note is explicit: WiMAX unsupported since NM 1.2.0, API deprecated in 1.22.

