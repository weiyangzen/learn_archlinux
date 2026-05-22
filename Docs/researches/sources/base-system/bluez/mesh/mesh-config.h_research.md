# Research: sources/base-system/bluez/mesh/mesh-config.h

## Purpose
Defines mesh configuration data model structs and public persistence API used by runtime components.

## Important symbols/config
- Struct graph: node -> elements -> models, plus net/app keys, comp pages, modes, publish/subscription state.
- Save/load/reset lifecycle APIs: `mesh_config_create/load_nodes/save/release/reset/destroy_nvm`.
- Update APIs for keys, model binding/pub/sub, transport params, IV index, composition IDs, token/device key.

## Dependencies
- Uses ELL queues and mesh constants; implemented by JSON backend.

## Integration role
Canonical schema and operations for persistent node configuration.

## Risks
- API breadth means partial caller misuse can produce inconsistent disk state.

## Study notes
Field semantics map directly to `node.json`; combine with `mesh-config-json.c` for serialization rules.
