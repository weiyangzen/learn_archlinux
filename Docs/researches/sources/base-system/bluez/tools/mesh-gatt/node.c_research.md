# Research: sources/base-system/bluez/tools/mesh-gatt/node.c

## Purpose
Manages in-memory mesh node topology/state, local node registration, model callback binding, and local inbound model dispatch.

## Important Symbols / Config
- Core structs: `mesh_node`, `mesh_element`, `mesh_model` with bindings/subscriptions/publication.
- Registry functions: `node_new`, `node_find_by_addr/uuid`, `node_free`, `node_cleanup`.
- Composition parser: `node_parse_composition` builds elements/models from composition data.
- Local dispatch: `node_local_data_handler` with replay-protection checks and model callback delivery.
- Model registration: `node_local_model_register` and vendor variant with restoration callback.

## Dependencies
- Uses key bindings from `keys.h`, network sequence/IV APIs, and persistence updates for replay tracking.

## Integration Role
Shared state hub connecting config/provisioning/network layers to per-model logic.

## Risks
- Replay check logic is subtle and easy to regress.
- TODO gaps around deleting dependent bindings/subscriptions on key deletion.
- Some null checks are weak (`node_model_pub_set` checks `model` twice, not `model->pub` allocation result).

## Study Notes
Model-level behavior is effectively driven through this file; inspect callback wiring before troubleshooting model command handling.
