# Research: sources/base-system/bluez/tools/mesh-gatt/local_node.json

## Purpose
Sample/default local node description including composition and local configuration state.

## Important Symbols / Config
- Contains `netKeys`, `appKeys`, `IVindex`, `IVupdate`, and `sequenceNumber` fields.
- Composition includes SIG models `0000`, `0001`, `1001` for element 0.
- Configuration sets default TTL and model binding (`modelId` `1001` bound to app key `1`).

## Dependencies
- Parsed by `prov_db_read_local_node` path in `prov-db.c`.
- Must align with expected schema fields used by parser (`composition`, `configuration`, `elements`).

## Integration Role
Bootstraps local node state before network/session operations.

## Risks
- Key material not present in this file; incomplete local config can produce runtime fallback behavior.
- Schema URL is informational only; parser does not enforce schema formally.

## Study Notes
Cross-check `lowPower` naming with parser (`lowPower` expected there, while other code may use `lpn`).
