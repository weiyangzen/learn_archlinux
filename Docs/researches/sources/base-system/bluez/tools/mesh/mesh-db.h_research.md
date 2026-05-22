# Research: sources/base-system/bluez/tools/mesh/mesh-db.h

## Purpose
Declares full persistence API used by mesh tooling for creating/loading/updating/exporting mesh configuration DB content.

## Important Symbols
- DB lifecycle: `mesh_db_create`, `mesh_db_load`.
- Global state access: token and IV index getters/setters.
- Network keys/app keys CRUD + phase updates.
- Node lifecycle and per-node config APIs (features, model bind/sub/pub, heartbeat).
- Group and rejected-address APIs.
- Export pipeline APIs (`prepare_export`, `set_*_key`, `finish_export`).

## Dependencies
- Includes `mesh/mesh-config.h`.
- Forward-declares `struct mesh_group` and `struct model_pub` used by cfg/remote modules.

## Integration Role
Central contract between command processing (`cfgcli.c`), in-memory tracking (`keys.c`, `remote.c`), and JSON persistence implementation (`mesh-db.c`).

## Risks
- Very broad API surface makes behavior coupling tight; schema changes ripple widely.

## Study Notes
- Header is the best single index of all mutable mesh-db facets supported by tool.
