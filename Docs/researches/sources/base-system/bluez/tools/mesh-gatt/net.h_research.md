# Research: sources/base-system/bluez/tools/mesh-gatt/net.h

## Purpose
Public interface for mesh network/session lifecycle, state getters/setters, address allocation, and packet transmission.

## Important Symbols / Config
- Session APIs: `net_session_open`, `net_session_close`, `net_data_ready`.
- Send APIs: `net_access_layer_send`, `net_ctl_msg_send`.
- Sequence/IV APIs: `net_get_iv_index`, `net_set_iv_index`, `net_get_seq_num`, `net_set_seq_num`.
- Address management: `net_add_address_pool`, `net_obtain_address`, `net_reserve_address_range`, `net_release_address`.

## Dependencies
- DBus proxy integration and node/model dispatch callbacks.

## Integration Role
Core control plane used by provisioning and model layers to move mesh PDUs over GATT proxy.

## Risks
- Header exposes many mutable state operations; ordering mistakes can desynchronize on-disk DB and in-memory state.

## Study Notes
`mesh_model_recv` is declared but this file set routes data through `node_local_data_handler` paths.
