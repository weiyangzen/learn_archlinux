# Research: sources/base-system/networkmanager/src/core/vpn/nm-vpn-connection.h

Source group: `group-003997-7f4815ddfd88`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/base-system/networkmanager/src/core/vpn/nm-vpn-connection.c`
- **Purpose:** Implements the full VPN active-connection lifecycle in NetworkManager: plugin startup/discovery over D-Bus, secret negotiation, state transitions, L3/IP/DNS/route assembly, firewall zone updates, dispatcher hooks, and teardown.
- **Important symbols/configuration:**
  - Core state machines: `VpnState` (`STATE_WAITING` → `STATE_ACTIVATED`/`STATE_FAILED`) and `SecretsReq` multi-pass secret flow.
  - Private runtime container: `NMVpnConnectionPrivate` (D-Bus owner state, `NML3Cfg` handles, `l3cds[]`, timers/sources, gateway/address metadata, persistence flags).
  - L3 config layers: `L3CDType` (`GW_EXTERN`, `STATIC`, `GENERIC`, `IP_4`, `IP_6`) merged in `nm_vpn_connection_get_l3cd()`.
  - Transition engine: `_set_vpn_state()` maps to `NMActiveConnection` state, emits `VpnStateChanged`, runs dispatcher actions (`VPN_PRE_UP/UP/PRE_DOWN/DOWN`), performs cleanup.
  - D-Bus plugin calls/signals: `Connect`, `ConnectInteractive`, `NeedSecrets`, `NewSecrets`, `Disconnect`; handlers for `Failure`, `StateChanged`, `SecretsRequired`, `Config`, `Ip4Config`, `Ip6Config`.
  - Routing controls: `get_route_table()`, `nm_vpn_connection_get_ip_route_metric()`, merge flags honoring `ignore-auto-routes`, `never-default`, `ignore-auto-dns`.
- **Dependencies:** Deep coupling with NM core subsystems: `NMActiveConnection`, `NMSettingsConnection`, `NMAgentManager`, `NML3Cfg/NML3ConfigData`, `NMPlatform`, `NMFirewalldManager`, `NMDispatcher`, `NMPacrunnerManager`, `NMNetns`, and VPN plugin metadata (`NMVpnPluginInfo`).
- **Integration role:** This is the execution core for one VPN session. `nm-vpn-manager` selects plugin and calls `nm_vpn_connection_activate()`, then this file orchestrates all runtime behavior until deactivation/failure.
- **Risks/edge cases:**
  - Asynchronous complexity (many callbacks, sources, cancellables) raises ordering/race risks (service owner changes, delayed device creation, timeout vs late config).
  - Compatibility branches for old/new plugin config signatures (especially IPv6 routes) are error-prone.
  - IPv4 variant parsing notes endian caveat; relies on same-host/plugin expectations.
  - `FIXME` notes indicate known gaps (VRF parent handling, proxy config ownership transition).
  - Persistence behavior (`service_can_persist` vs `connection_can_persist`) can trigger retry paths that need careful external handling.
- **Study notes:** Trace activation from `nm_vpn_connection_activate()` → `_name_owner_changed()` → `_secrets_get()` → `really_activate()` → config signal handlers → `_check_complete()` → `_apply_config()` → `STATE_PRE_UP/ACTIVATED`. Then trace teardown via `_set_vpn_state(STATE_DEACTIVATING/FAILED/DISCONNECTED)` and `vpn_cleanup()`.

### `sources/base-system/networkmanager/src/core/vpn/nm-vpn-connection.h`
- **Purpose:** Public/internal interface for `NMVpnConnection` object used by core VPN manager and other NM components.
- **Important symbols/configuration:**
  - Type/macros: `NM_TYPE_VPN_CONNECTION`, cast/check helpers.
  - Properties/signals constants: `NM_VPN_CONNECTION_VPN_STATE`, `NM_VPN_CONNECTION_BANNER`, internal retry/state-change signals.
  - API surface: constructor, activate/deactivate/disconnect, getters for VPN state/service/banner, interface/ifindex/gateways, merged L3 config, route metric.
- **Dependencies:** Exposes types from `nm-active-connection`, `nm-vpn-plugin-info`, device/auth subject headers, and D-Bus VPN interface enums.
- **Integration role:** Contract boundary consumed by `nm-vpn-manager.c` and likely higher NM orchestration code; hides implementation details from the large `.c`.
- **Risks/edge cases:** Interface is broad and stateful; callers must respect lifecycle assumptions (valid applied connection/device, timing of getters).
- **Study notes:** Use this file as the API map first, then match each function to implementation in `nm-vpn-connection.c`.

### `sources/base-system/networkmanager/src/core/vpn/nm-vpn-manager.c`
- **Purpose:** Global VPN plugin/service manager: discovers plugin descriptors, monitors plugin directories for add/remove, enforces plugin capability constraints, and initiates activation of `NMVpnConnection`.
- **Important symbols/configuration:**
  - `NMVpnManagerPrivate`: plugin list, `/etc` and `/usr/lib` monitors, `active_services` lock table for single-connection plugins.
  - Activation gatekeeper: `nm_vpn_manager_activate_connection()` validates base device state, plugin existence, multi-connection support, and private-connection compatibility.
  - Plugin refresh path: `vpn_dir_changed()` handles create/delete/change events with validation before adding/removing plugin info.
  - Singleton: `NM_DEFINE_SINGLETON_GETTER(... nm_vpn_manager_get ...)`.
- **Dependencies:** `NMVpnPluginInfo` utilities/list management, `NMVpnConnection` APIs, `NMSettingVpn` and connection permission helpers, GLib file monitor stack.
- **Integration role:** Entry point for turning a configured VPN active connection into a running plugin-backed session. Delegates runtime mechanics to `nm-vpn-connection.c`.
- **Risks/edge cases:**
  - Explicitly avoids in-place reload of existing plugin files; requires delete/re-add semantics.
  - Runtime plugin directory monitoring can race with activation attempts if files appear/disappear.
  - Single-active-service guard relies on proper state notification/unref path (`vpn_state_changed` cleanup).
- **Study notes:** Read alongside plugin-info loader/validator code to understand service-file trust rules and precedence (`/usr/lib` loaded before `/etc`).

### `sources/base-system/networkmanager/src/core/vpn/nm-vpn-manager.h`
- **Purpose:** Header contract for the VPN manager singleton and activation API.
- **Important symbols/configuration:**
  - Type macros for `NMVpnManager`.
  - Public methods: `nm_vpn_manager_get_type()`, `nm_vpn_manager_get()`, `nm_vpn_manager_activate_connection(...)`.
- **Dependencies:** Includes `nm-vpn-connection.h`; otherwise intentionally minimal.
- **Integration role:** Thin facade used by the rest of NM core to access VPN activation policy and plugin registry.
- **Risks/edge cases:** API is intentionally narrow; most behavior assumptions are implicit in `.c` (device must already be active, plugin must be installed, etc.).
- **Study notes:** Treat this as the minimal orchestration API; implementation details and constraints live in `nm-vpn-manager.c`.

