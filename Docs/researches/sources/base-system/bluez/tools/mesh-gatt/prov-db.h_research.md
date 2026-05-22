# Research: sources/base-system/bluez/tools/mesh-gatt/prov-db.h

## Purpose
Declares persistence APIs for provisioning database and local-node JSON state synchronization.

## Important Symbols / Config
- Read/display: `prov_db_read`, `prov_db_read_local_node`, `prov_db_show`.
- Mutation: node add/composition, key lists, bindings, subscriptions, TTL, IV/SEQ, publication state.

## Dependencies
- Depends on `mesh_node` objects and GLib list types.

## Integration Role
Single persistence boundary between runtime mesh state and JSON files.

## Risks
- API writes are fine-grained and frequent; I/O failures can leave partially updated persistence.

## Study Notes
When chasing state mismatch, compare these function call sites against `node.c` and `net.c` sequence/IV updates.
