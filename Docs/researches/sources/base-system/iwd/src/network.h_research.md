# Research: sources/base-system/iwd/src/network.h

Source group: `group-003464-f29b30aceb23`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/base-system/iwd/src/netdev.c`
**Purpose**
- Core netdevice orchestration layer for IWD: owns interface lifecycle, nl80211/rtnetlink messaging, connection state machine, key installation, roaming, RSSI/CQM handling, action-frame handling, and cleanup.

**Important symbols/configuration**
- `struct netdev`: central per-interface state (ifindex/wdev, flags, callbacks, handshake/eapol/auth objects, command IDs, timers, RSSI config, feature flags).
- `struct netdev_handshake_state`: extends `handshake_state` with nl80211 key-command tracking and completion flags.
- `enum connection_type`: softmac/fullmac and offload variants (`SAE`, `PSK`, `8021X` offload).
- Global config thresholds loaded in `netdev_init()` from:
  - `NETDEV_ROAM_THRESHOLD`
  - `NETDEV_ROAM_THRESHOLD_5G`
  - `NETDEV_CRITICAL_ROAM_THRESHOLD`
  - `NETDEV_CRITICAL_ROAM_THRESHOLD_5G`
  - `NETDEV_ADDRESS_RANDOMIZATION`
- Module wiring in `netdev_init()`:
  - handshake key install callbacks (`__handshake_set_install_*`)
  - EAPOL tx/rekey/PMK callbacks
  - FT tx callback
  - PMKSA driver callbacks

**Dependencies**
- Linux nl80211/rtnetlink + raw packet socket paths.
- ELL (`l_genl`, `l_netlink`, `l_timeout`, `l_queue`, `l_io`, watchlist).
- IWD subsystems: `wiphy`, `scan`, `handshake`, `eapol`, `sae`, `fils`, `owe`, `auth-proto`, `ft`, `pmksa`, `frame-xchg`, `diagnostic`.

**Integration role**
- Receives kernel events (`mlme`, `scan`, `config`, unicast) and translates them to internal callbacks/events (`NETDEV_EVENT_*`, connect/disconnect callbacks, station watches).
- Bridges userspace auth/EAPOL with kernel control-port and key APIs.
- Arbitrates feature-dependent connect paths (softmac auth/assoc vs CMD_CONNECT/offload).

**Risks**
- Heavy async state coupling (many command IDs + timers + shared `user_data`); race-prone during abort/reassoc/FT/mac-change.
- Multiple deliberate kernel/driver workarounds (`ignore_connect_event`, CQM polling fallback, auth retry scan path) increase branching complexity.
- Uses static buffer in `netdev_get_path()` (not thread-safe if accessed concurrently).
- Error handling often deauth/disconnects aggressively; regressions can appear as transient connect failures.

**Study notes**
- Read in this order: `netdev_connect_common()` → event handlers (`netdev_authenticate_event`, `netdev_associate_event`, `netdev_connect_event`) → key install callbacks (`netdev_set_tk/gtk/igtk/ext_tk`) → `try_handshake_complete()` → `netdev_connect_ok()/netdev_connect_free()`.
- For roaming/FT: `netdev_roam_event()` and `netdev_ft_reassociate()` reset semantics are key.
- For signal logic: compare CQM path vs polling fallback (`netdev_cqm_event_*`, `netdev_rssi_polling_update`).

---

## `sources/base-system/iwd/src/netdev.h`
**Purpose**
- Public API and type contracts for netdevice operations/events used by station/network and related modules.

**Important symbols/configuration**
- Result/event enums: `netdev_result`, `netdev_event`, `netdev_watch_event`.
- Interface types mirrored from nl80211 (`enum netdev_iftype`).
- Config keys exposed as macros (`NETDEV_*` thresholds/address randomization).
- Callback typedefs for connect/disconnect, event filter, neighbor report, preauth, station diagnostics, watches.

**Dependencies**
- Forward declarations for `scan_bss`, `handshake_state`, `diagnostic_station_info`, `l_genl_msg`.

**Integration role**
- Defines boundary for connect/disconnect/reassociate/FT, RSSI reporting, station queries, interface mode changes, and watch registration.

**Risks**
- Large API surface with mixed sync/async semantics; misuse can leak callbacks/state.
- `netdev_del_station()` is declared here but not visible in provided `netdev.c` excerpt; verify implementation location during deeper audit.

**Study notes**
- Use this header as the map for callback contracts before reading `netdev.c` internals.

---

## `sources/base-system/iwd/src/network.c`
**Purpose**
- Per-SSID network object management: credential loading/agent prompting, BSS list/ranking/selection, known-network integration, D-Bus `Network` interface, and connect flow handoff to `station/netdev`.

**Important symbols/configuration**
- `struct network`: SSID/security + settings/known-network metadata + BSS queues + secret queues + pending async connect state.
- Credential paths:
  - PSK/SAE: `network_load_psk`, `network_set_handshake_secrets_psk`
  - 802.1X: `eap_check_settings`, agent-driven secret collection
- Transition-disable handling: `network_set_transition_disable`, enforcement in `network_can_connect_bss`.
- Ranking: `network_rank_update`, `network_rankmod`.
- D-Bus methods/properties: `Connect`, `Name`, `Connected`, `Device`, `Type`, `KnownNetwork`, `ExtendedServiceSet`.

**Dependencies**
- `station`, `scan`, `knownnetworks`, `storage`, `agent`, `eap`, `handshake`, `wiphy`, `blacklist`, `dbus`, `erp`.

**Integration role**
- Converts scan-visible BSS candidates plus policy/config into a connectable target and prepared handshake context.
- Synchronizes credential/config changes back to storage and known-network records.
- Handles delayed connect flows for ANQP and OWE-hidden workflows.

**Risks**
- Multiple deferred-connect states (`connect_after_anqp`, `connect_after_owe_hidden`, `agent_request`) can create subtle ordering/cancellation bugs.
- Security policy gating is complex (WPA3/6GHz/transition-disable); incorrect capability assumptions can reject valid BSS or allow weak fallback.
- Secret lifecycle must remain strict (memory wiping and queue cleanup paths).

**Study notes**
- Trace connect pipeline: `network_connect()` → `network_bss_select()` → `__network_connect()` → security-specific path → `station_connect_network()`.
- For policy behavior, focus on `network_can_connect_bss()` and transition-disable bits.

---

## `sources/base-system/iwd/src/network.h`
**Purpose**
- Public interface for `network.c`: lifecycle, selection/ranking, handshake setup, connect entrypoints, settings sync, and BSS list operations.

**Important symbols/configuration**
- API for connect/autoconnect (`__network_connect`, `network_connect_new_hidden_network`), policy checks (`network_can_connect_bss`), and ranking (`network_rank_update`).
- Exposes helpers used by station/other modules (`network_handshake_setup`, `network_blacklist_add`, ERP cache access).

**Dependencies**
- Forward declarations for `station`, `scan_bss`, `handshake_state`, `erp_cache_entry`, D-Bus message types.

**Integration role**
- Defines contract between station logic and per-network state management.

**Risks**
- Broad cross-module surface; ABI/API drift can break station-network coupling quickly.

**Study notes**
- Use as checklist when mapping callers in `station.c` and credential/connection control flow.

---

## `sources/base-system/iwd/src/nl80211cmd.c`
**Purpose**
- Utility lookup table translating nl80211 command IDs to human-readable names.

**Important symbols/configuration**
- `cmd_table[]`: static mapping `{NL80211_CMD_*, "Label"}`.
- `nl80211cmd_to_string(uint32_t cmd)`: linear search, fallback `"Unknown"`.

**Dependencies**
- `linux/nl80211.h` constants; header declaration in `nl80211cmd.h`.

**Integration role**
- Used primarily for debug/logging clarity (e.g., netdev notifications).

**Risks**
- Table can drift as kernel adds commands; unknown values degrade logs but not behavior.
- Linear lookup is fine at this size, but not constant-time.

**Study notes**
- If adding newer nl80211 commands, update this table to keep diagnostics useful.

---

## `sources/base-system/iwd/src/nl80211cmd.h`
**Purpose**
- Minimal declaration header for `nl80211cmd_to_string()`.

**Important symbols/configuration**
- `const char *nl80211cmd_to_string(uint32_t cmd);`

**Dependencies**
- Implicitly relies on `uint32_t` visibility from includer context.

**Integration role**
- Shared logging utility API for modules handling nl80211 command IDs.

**Risks**
- Header itself is trivial; main risk is include-order dependence for `uint32_t` if not already available.

**Study notes**
- Keep paired with `nl80211cmd.c`; changes are usually additive to mapping table only.

