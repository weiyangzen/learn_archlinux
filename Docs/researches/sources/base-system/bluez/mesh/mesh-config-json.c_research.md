# Research: sources/base-system/bluez/mesh/mesh-config-json.c

## Purpose
JSON-backed persistence engine for mesh node configuration (`node.json`), including load/parse/validate, incremental updates, atomic save strategy, and node directory lifecycle.

## Important symbols/config
- Core state: `struct mesh_config` holds JSON object, node path, uuid, write cache state, pending idle saves.
- Parsing pipeline: `load_node` -> `read_node` -> net/app keys, composition, features, elements/models/pub/sub/bindings.
- Write/update APIs mirror `mesh-config.h`: key add/update/delete, model binding/pub/sub changes, modes, IV index, TTL, token/device key, composition pages.
- Key refresh handling: old/new key fields and phase transitions; `finish_key_refresh` cleanup.
- Save mechanics:
- `mesh_config_save(no_wait)` optionally queues idle writes.
- `idle_save_config` writes `.tmp`, rotates `.bak`, renames atomically.
- Sequence cache optimization (`MIN_SEQ_CACHE_*`) overcommits persisted seq to reduce disk churn while preserving monotonic safety.
- Loader fallback: if `node.json` fails, tries `node.json.bak` and restores.

## Dependencies
- `json-c`, ELL queues/idles/helpers, filesystem APIs (`open`, `rename`, `mkdir`, `opendir`).

## Integration role
Authoritative persistence backend for nearly all control-plane mutations performed by config server, manager, net/app key layers, and node startup.

## Risks
- JSON schema assumptions are strict; malformed fields drop node load.
- Async idle-save queueing can defer writes; abrupt process death may lose latest non-cached fields.
- Partial key-refresh writes can leave mixed old/new fields requiring careful recovery.

## Study notes
When debugging persistent state issues, inspect: sequence cache logic, `.tmp/.bak` rotation, and model property deletion/addition helpers.
