# Research: sources/base-system/bluez/obexd/client/transport.c

## Purpose
Simple registry for OBEX client transports (`struct obc_transport`) with lookup by name.

## Important symbols/config
- Global list: `static GSList *transports`.
- APIs:
  - `obc_transport_find(name)` (case-insensitive).
  - `obc_transport_register(transport)` with duplicate-name check.
  - `obc_transport_unregister(transport)`.

## Dependencies
- GLib GSList and string utilities.
- Logging helpers.

## Integration role
Used by transport modules (currently Bluetooth) and `session.c` transport lookup.

## Risks
- No locking; assumes serialized access.
- Duplicate protection only on `.name`.

## Study notes
- Mirrors design of driver registry (`driver.c`).
