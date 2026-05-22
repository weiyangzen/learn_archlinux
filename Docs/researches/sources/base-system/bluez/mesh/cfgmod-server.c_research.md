# Research: sources/base-system/bluez/mesh/cfgmod-server.c

## Purpose
Implements the Bluetooth Mesh Configuration Server model receive handler and status message generation.

## Important symbols/config
- Dispatcher: `cfg_srv_pkt` parses opcode and validates message sizes.
- Publication/subscription handlers: `config_pub_get/set`, `cfg_sub_*`, `config_sub_del_all`.
- Key management handlers: `cfg_appkey_msg`, `cfg_netkey_msg`, `cfg_key_refresh_phase`.
- Feature/state handlers: relay/proxy/friend/beacon/default TTL/network transmit/heartbeat.
- Composition handling: `get_composition` supports page negotiation (`supported_pages={128,0}`).
- Persistence coupling: writes through `mesh_config_*` APIs after successful runtime changes.

## Dependencies
- Heavy use of `mesh_model_*`, `mesh_net_*`, `appkey_*`, `node_*`, `mesh_config_*`.

## Integration role
Primary control-plane endpoint for node configuration from remote config clients.

## Risks
- Many branches rely on exact size validation; malformed but near-valid packets are dropped silently (`return true`/`return 0` cases).
- Runtime success plus storage failure returns `MESH_STATUS_STORAGE_FAIL`, requiring caller retry/reconcile.

## Study notes
`cfg_srv_pkt` is the best single place to map mesh config opcodes to internal state mutations.
