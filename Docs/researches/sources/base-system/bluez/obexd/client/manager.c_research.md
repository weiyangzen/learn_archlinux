# Research: sources/base-system/bluez/obexd/client/manager.c

## Purpose
Top-level OBEX client manager exposing `org.bluez.obex.Client1` for session creation/removal and orchestrating module initialization.

## Important symbols/config
- Core interface/path:
  - `CLIENT_INTERFACE="org.bluez.obex.Client1"`
  - `CLIENT_PATH="/org/bluez/obex"`
- Methods:
  - `CreateSession(destination, a{sv})` parses keys `Source`, `Target`, `Channel`, `PSM`.
  - `RemoveSession(session_path)` verifies sender ownership.
- Session tracking:
  - `static GSList *sessions` with helpers `find_session`, `release_session`, `unregister_session`.
- Async create flow:
  - `obc_session_create(..., create_callback, send_data)`; callback registers session object path then replies.
- Module table:
  - transport/service modules loaded in order: bluetooth, opp, ftp, pbap, sync, map, bip.

## Dependencies
- Internal manager DBus connection accessor: `manager_dbus_get_connection()`.
- Session API for create/register/shutdown.
- All feature module init/exit hooks.

## Integration role
Entry point for clients to allocate OBEX sessions; acts as glue between daemon DBus exposure and per-profile implementations.

## Risks
- `CreateSession` rejects both channel+psm simultaneously but does not validate many other dict combinations.
- Module initialization failures are non-fatal (`continue`), so capability set may be partial without hard error.

## Study notes
- `RemoveSession` authorization uses session owner string recorded at creation.
- Manager does not directly expose transfer operations; those are profile/session interfaces.
