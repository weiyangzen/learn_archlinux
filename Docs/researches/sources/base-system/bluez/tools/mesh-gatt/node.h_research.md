# Research: sources/base-system/bluez/tools/mesh-gatt/node.h

## Purpose
Declares mesh node model/state structures and APIs for node registry, composition, model bindings/subscriptions, and local model callbacks.

## Important Symbols / Config
- Action enums: `ACTION_ADD`, `ACTION_UPDATE`, `ACTION_DELETE`.
- Core structs: `prov_svc_data`, `mesh_node_composition`, `mesh_publication`, `mesh_model_ops`.
- APIs for node creation/lookup, key association, composition parsing, publication/subscription edits, and local model registration.

## Dependencies
- Used by provisioning (`prov.c`), config handlers, database persistence (`prov-db.c`), and network dispatch (`net.c`).

## Integration Role
In-memory topology/config source of truth for both local and remote nodes.

## Risks
- API permits many partial-state transitions; caller must enforce valid sequencing.

## Study Notes
Local node callbacks (`recv/bind/pub/sub`) are the model-level extension point used by config/onoff behavior.
