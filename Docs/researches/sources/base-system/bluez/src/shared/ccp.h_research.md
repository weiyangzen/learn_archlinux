# Research: sources/base-system/bluez/src/shared/ccp.h

## Purpose
Defines public CCP API for creating/attaching CCP sessions, debugging hooks, event callback registration, and user-data plumbing.

## Important Symbols and Config
- Opaque types: `bt_ccp`, `bt_ccp_db`, `bt_ccp_session_info`.
- Callback types: debug/destroy and event struct `bt_ccp_event_callback` (currently `call_state`).
- Main API: `bt_ccp_register`, `bt_ccp_attach/detach`, `bt_ccp_new/ref/unref`, callback/user-data setters.

## Dependencies
- Uses forward declarations for `gatt_db` and `bt_gatt_client` ecosystem.
- Implemented in `ccp.c`.

## Integration Role
Thin interface layer for CCP consumers and profile managers; isolates implementation details and lifecycle handling.

## Risks
- Header currently exposes limited semantic callback surface relative to rich characteristic set in implementation.
- No explicit thread-safety guarantees in API contract.

## Study Notes
- API shape mirrors other BlueZ profile modules (attach to gatt client + optional debug callback).
