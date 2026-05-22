# Research: sources/base-system/bluez/test/test-device

## Purpose
CLI management tool for `Device1` objects: list/create/remove/connect/disconnect and property get/set.

## Important symbols/config
- Commands include `list`, `create`, `remove`, `connect`, `disconnect`, `class`, `name`, `alias`, `trusted`, `blocked`.
- Uses async callbacks for legacy `CreateDevice`; other operations mostly synchronous.
- Device lookup delegates to `bluezutils.find_device`.

## Dependencies
- `dbus`, GLib mainloop, `optparse`, `bluezutils`.

## Integration role
General device control utility used during functional Bluetooth stack testing.

## Risks
- Contains legacy APIs (`CreateDevice`) that may not exist on modern BlueZ daemons.
- Broad exception handling for path vs address resolution.

## Study notes
Demonstrates practical Device1 property operations and profile connection calls.
