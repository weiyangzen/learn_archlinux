## Purpose
`node.h` defines the mesh node public API used across the BlueZ mesh daemon for node lookup, lifecycle operations, persistence coordination, mode/config accessors, and app attach/join flows.

## Important Symbols And Config
- Forward declarations: `mesh_node`, `mesh_net`, `mesh_io`, `mesh_agent`, `mesh_config`, `mesh_prov_node_info`.
- Callback contracts:
  - `node_ready_func_t(void *user_data, int status, struct mesh_node *node)`
  - `node_join_ready_func_t(struct mesh_node *node, struct mesh_agent *agent)`
- Lifecycle methods:
  - `node_create`, `node_import`, `node_join`, `node_attach`, `node_remove`, `node_cleanup_all`.
- Node state/mode API:
  - Feature mode getters/setters (`relay/proxy/beacon/mpb/friend/lpn`)
  - `node_default_ttl_*`, `node_get/set_sequence_number`.
- Provisioning integration:
  - `node_add_pending_local`, `node_finalize_new_node`, `node_refresh`, candidate key helpers.

## Dependencies
- Depends on ELL queue types (`struct l_queue`) and D-Bus message type (`struct l_dbus_message`) through function signatures.
- Used by mesh network/model/provisioning/config modules as the primary node facade.

## Integration Role
- Serves as the inter-module boundary around node internals.
- Exposes only opaque `mesh_node` access while allowing high-level operations:
  - inbound provisioning completion hooks,
  - application ownership and object-path lookups,
  - storage/bootstrap entry points.

## Risks And Edge Cases
- Large surface area means weak API contracts can ripple broadly.
- Caller must observe lifetime rules around returned pointers (`token`, `uuid`, `dev_key`, composition buffers).
- Some functions imply persistent writes (`node_refresh`, mode setters, sequence updates) and should be called with failure handling.

## Study Notes
- Treat this header as the node service map.
- Pair each prototype with implementation in `node.c` before making behavior changes.
- Pay special attention to token/attach and provisioning-refresh functions; they define cross-module invariants.

