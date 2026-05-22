# Research: sources/base-system/bluez/obexd/src/service.h

## Purpose
Declares OBEX service driver ABI used by plugins/services.

## Important symbols/config
- `struct obex_service_driver` fields:
- Identity/routing: `name`, `service` bitmask, `channel`, `port`, `secure`, `target`, `who`, optional SDP `record`.
- Operation callbacks: `connect`, `progress`, `get`, `put`, `chkput`, `setpath`, `action`, `disconnect`, `reset`.
- Constant `OBEX_PORT_RANDOM` for dynamic port binding.
- Registry APIs for register/unregister/list/find.

## Dependencies
- Session type and GLib/standard integer types.

## Integration role
Defines extension point for profile implementations (OPP/PBAP/MAP/etc.) to plug protocol behavior into core engine.

## Risks
- Many callbacks optional; implementers and callers must align on fallback/error behavior.

## Study notes
- `chkput` offers pre-transfer policy gate before data streaming.
