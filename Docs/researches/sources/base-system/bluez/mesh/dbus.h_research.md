# Research: sources/base-system/bluez/mesh/dbus.h

## Purpose
Declares mesh daemon D-Bus utility surface for bus access, error mapping, payload helpers, and timeout-aware calls.

## Important symbols/config
- Constants: `BLUEZ_MESH_PATH`, `BLUEZ_MESH_SERVICE`, `DEFAULT_DBUS_TIMEOUT`.
- Helpers: byte array append, `{sv}` dict entry append, interface matching.
- Request helper: `dbus_send_with_timeout`.

## Dependencies
- ELL D-Bus types/functions.

## Integration role
Common utility header used by manager/node/agent/key export code paths.

## Risks
- Misuse of timeout wrapper can leak callbacks if not paired with expected lifecycle.

## Study notes
Error code translation contract depends on `error.h` enum ordering.
