# Research: sources/base-system/bluez/obexd/src/manager.h

## Purpose
Public API for manager/D-Bus layer used by protocol and daemon lifecycle code.

## Important symbols/config
- Defines service name `OBEXD_SERVICE` (`org.bluez.obex`).
- Session/transfer registration and property signal helpers.
- `manager_request_authorization()` for agent-mediated push approval.
- `manager_dbus_get_connection()` exposes retained bus connection reference.

## Dependencies
- dbus headers and forward declarations of session/transfer structs.
- `manager.c` implementation.

## Integration role
Connects lower-level OBEX data path with upper-level D-Bus interfaces and authorization policy.

## Risks
- API assumes caller handles object lifetime correctly around async property emissions.

## Study notes
- Thin header; semantics mostly defined in `manager.c`.
