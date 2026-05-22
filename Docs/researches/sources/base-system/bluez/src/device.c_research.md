# Research: `sources/base-system/bluez/src/device.c`

## Purpose
`device.c` is the core implementation of BlueZ `org.bluez.Device1` behavior and internal per-remote-device lifecycle management. It owns discovery, connection/disconnection, pairing/authentication workflows, GATT/SDP service resolution, D-Bus property/method plumbing, and persistent storage synchronization for a device.

## Important Symbols and Config
- `struct btd_device`: central state container (addressing/privacy, bearer state, services, auth/bonding state, ATT/GATT handles, storage-related fields, wake flags, current/pending mgmt flags).
- D-Bus API tables:
  - `device_methods[]`: `Connect`, `Disconnect`, `Pair`, `ConnectProfile`, `DisconnectProfile`, `GetServiceRecords`, etc.
  - `device_properties[]`: `Address`, `Paired`, `Connected`, `UUIDs`, `ManufacturerData`, `ServiceData`, `WakeAllowed`, `PreferredBearer`, etc.
- Bearer and policy helpers:
  - `select_conn_bearer`, `device_set_prefer_bearer[_str]`, `device_set_auto_connect`.
- Discovery/service resolution:
  - `device_browse_sdp`, `device_browse_gatt`, `device_svc_resolved`, `update_bredr_services`, `register_gatt_services`.
- Connection/auth/bonding pipeline:
  - `dev_connect`, `device_connect_profiles`, `device_connect_le`, `pair_device`, `device_bonding_complete`, `device_cancel_authentication`.
- Storage/persistence:
  - `store_device_info_cb`, `store_services`, `store_gatt_db`, `load_info`, `load_att_info`, `load_gatt_db`.
- Runtime knobs from `btd_opts` heavily shape behavior:
  - `gatt_cache`, `refresh_discovery`, `reverse_discovery`, `gatt_client`, `gatt_channels`, `gatt_mtu`, `gatt_seclevel`, `name_request_retry_delay`, `tmpto`, `jw_repairing`.

## Dependencies
- BlueZ subsystems: `adapter`, `bearer`, `profile`, `service`, `agent`, `sdp-client`, `gatt-database`, `settings`, `storage`, `set`.
- Shared components: `shared/att`, `shared/gatt-db`, `shared/gatt-client`, `shared/gatt-server`, `shared/ad`, `shared/queue`, `shared/timeout`, `shared/util`.
- Transport/protocol libs: `btio`, legacy `attrib` stack (`g_attrib`), Bluetooth headers (`sdp`, `uuid`, `mgmt`).
- IPC/runtime: `glib`, `gdbus`, `dbus`.

## Integration Role
- Acts as the adapter-facing device state machine and the D-Bus-facing API implementation simultaneously.
- Bridges kernel mgmt events and profile layer behavior to user-visible `Device1` properties/signals.
- Persists and restores long-lived state (trust/blocking, service cache, keys, bearer preference, wake behavior) so behavior survives daemon restart.
- Coordinates both BR/EDR and LE bearers including dual-mode preference/fallback logic.

## Risks and Edge Cases
- High state complexity: many flags/timers (`temporary`, `pending_paired`, `svc_refreshed`, `auto_connect`, `pending_flags`, etc.) can create subtle order-dependent bugs.
- Dual-stack overlap: BR/EDR + LE coexistence and fallback paths can diverge if one bearer partially resolves services.
- Async race risk:
  - D-Bus owner disconnect watches,
  - timeout-based retries/discovery,
  - ATT connect/disconnect callbacks,
  - service state callbacks.
- Persistence integrity:
  - many write paths to key files (`info`, `cache`, `attributes`) and compatibility conversion paths; malformed/partial files can change behavior.
- Security/policy coupling:
  - auto-connect backoff on auth failure and wake flag override logic relies on consistent mgmt flag events.

## Study Notes
- Treat this file as several interleaved state machines: connection, discovery, pairing, and persistence.
- Start reading by call chains:
  1. `Connect`/`ConnectProfile` -> bearer selection -> browse -> profile connects.
  2. `Pair` -> agent auth callbacks -> `device_bonding_complete` -> service discovery.
  3. ATT attach -> GATT client ready -> service registration -> `ServicesResolved`.
- For modifications, explicitly map property signal emissions to state mutation points to avoid stale D-Bus state.
