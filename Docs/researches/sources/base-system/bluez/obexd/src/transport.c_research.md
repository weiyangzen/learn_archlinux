# Research: sources/base-system/bluez/obexd/src/transport.c

## Purpose
Registers and enumerates transport drivers (Bluetooth, TCP, etc.) for OBEX server startup.

## Important symbols/config
- Global list `drivers`.
- `obex_transport_driver_register/unregister` with duplicate name guard.
- `obex_transport_driver_list()` returns current registry.
- Internal name lookup `obex_transport_driver_find`.

## Dependencies
- GLib GSList.
- Transport ABI from `transport.h`.

## Integration role
Supplies `server.c` with available transports to pair with service drivers and create runtime listeners.

## Risks
- Name-based uniqueness means aliases/synonyms need explicit normalization by caller.

## Study notes
- New registrations are prepended, affecting iteration order in server creation.
