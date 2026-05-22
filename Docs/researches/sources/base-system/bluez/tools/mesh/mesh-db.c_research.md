# Research: sources/base-system/bluez/tools/mesh/mesh-db.c

## Purpose
Implements persistent JSON mesh configuration database lifecycle: create/load/save, node/key/group updates, composition ingestion, rejected-address tracking, and export formatting.

## Important Symbols
- Persistent state:
- `struct mesh_db { json_object *jcfg; char *cfg_fname; uint8_t token[8]; }`
- static singleton `cfg`.
- File I/O and atomic-ish save path:
- `save_config_file`, `save_config` with `.tmp` and `.bak` rename strategy.
- Core CRUD APIs (declared in `mesh-db.h`) for:
- network/app key records
- node add/delete/reset and per-node feature/config updates
- model bind/subscribe/publication state
- heartbeat and relay/proxy/friend/beacon/ttl/net transmit
- group and provisioner ranges
- network exclusions (rejected addresses)
- Parsing/lookup helpers:
- `get_node_by_unicast`, `get_node_by_uuid`, `get_model`, `get_element`, key/group loaders.
- Composition import path:
- `mesh_db_node_set_composition` parses page-0 composition and seeds model arrays.
- Export helpers:
- `mesh_db_prepare_export`, `mesh_db_set_device_key/net_key/app_key`, `mesh_db_finish_export`.

## Dependencies
- External libs: `json-c`, `ell`.
- BlueZ mesh helpers/macros: `mesh/mesh-defs.h`, `mesh/util.h`.
- Intra-tool modules: `keys.h`, `remote.h`, `cfgcli.h`, `model.h`.

## Integration Role
Authoritative storage adapter for mesh-cfgclient runtime:
- Receives successful config outcomes from `cfgcli.c` and remote/key modules.
- Rehydrates runtime state on load (`load_keys`, `load_remotes`, `load_rejected_addresses`).
- Supplies address ranges/groups and export output used by provisioning workflows.

## Risks
- Singleton global DB (`cfg`) restricts multi-instance use.
- Error-handling quality varies; some functions mutate JSON then fail late.
- Potential bug patterns present:
- `if (old_key && !(!add_u8_16(...))) return false;` double-negation logic appears inverted and can reject successful writes.
- `mesh_db_prepare_export` returns `false` in a pointer-typed function when cfg missing.
- Writes are not fsync-based; rename strategy improves safety but still vulnerable to crash windows.

## Study Notes
- Schema conventions rely on hex strings for many addresses/IDs (`%4.4x`, `%8.8x`).
- Good source for understanding BlueZ mesh CDB JSON shape and incremental update semantics.
