# Research: sources/base-system/bluez/tools/mesh-gatt/keys.h

## Purpose
Public key-management interface for app/net keys and key-refresh phase state.

## Important Symbols / Config
- KR phase constants: `KR_PHASE_NONE`, `KR_PHASE_ONE`, `KR_PHASE_TWO`, `KR_PHASE_INVALID`.
- Key CRUD APIs (`keys_app_key_add/delete/get`, `keys_net_key_add/delete/get`).
- Binding utility: `keys_app_key_get_bound`.

## Dependencies
- Implemented in `net.c`; consumed by config/client/server, provisioning DB, and transport logic.

## Integration Role
Central abstraction allowing other modules to manipulate keys without direct list access.

## Risks
- No locking primitives; assumes single-threaded event loop semantics.

## Study Notes
Even though declared standalone, this interface is tightly coupled to `net.c` internal structs.
