# Research: sources/base-system/bluez/tools/mesh/keys.c

## Purpose
Maintains in-memory relationship between NetKeys and bound AppKeys (including key refresh phase) and syncs selected updates to persistent mesh DB.

## Important Symbols
- `struct net_key { app_keys queue, idx, phase }`.
- Global queue: `net_keys`.
- Core APIs:
- `keys_add_net_key`, `keys_del_net_key`
- `keys_set_net_key_phase`, `keys_get_net_key_phase`
- `keys_add_app_key`, `keys_del_app_key`
- `keys_get_bound_key`, `keys_subnet_exists`, `keys_print_keys`
- Internal match/print helpers and DB cleanup hook (`delete_bound_appkey`).

## Dependencies
- `ell` queue/container APIs.
- `mesh/mesh-defs.h` key-refresh constants.
- `mesh-db.h` persistence functions for app/net key records.
- `src/shared/shell.h` for debug output.

## Integration Role
Bridges protocol operations in `cfgcli.c` with local state needed for packing commands (e.g., AppKey -> bound NetKey lookup) and durable storage updates.

## Risks
- Global mutable queue; no explicit teardown/reset API in this file.
- Partial persistence coupling: some operations can skip `save`, causing temporary divergence until later save path.

## Study Notes
- Binding lookup (`keys_get_bound_key`) is central for app-key command encoding and key-refresh completion logic.
