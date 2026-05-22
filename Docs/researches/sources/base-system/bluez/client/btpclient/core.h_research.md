# Research: sources/base-system/bluez/client/btpclient/core.h

## Purpose
Declares CORE service registration entry used by daemon startup.

## Important symbols/config
- `void core_register_service(struct btp *btp, struct l_dbus *dbus, struct l_dbus_client *client);`

## Dependencies
- Depends on `struct btp`, `struct l_dbus`, `struct l_dbus_client` type visibility from including units.

## Integration role
`btpclient.c` calls this after BTP transport connects; it initializes command routing for CORE opcodes.

## Risks
- Single exported function means lifecycle is asymmetric (register-only API in header); cleanup relies on broader process teardown or service-specific unregisters.

## Study notes
Minimal header by design; CORE unregister behavior is command-driven rather than explicit API-driven.
