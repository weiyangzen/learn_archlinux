# Research: sources/base-system/bluez/test/test-discovery

## Purpose
Runs discovery with optional scan filters and prints found/updated devices in compact or detailed format.

## Important symbols/config
- Supports filters: `UUIDs`, `RSSI`, `Pathloss`, `Transport` via `SetDiscoveryFilter`.
- Handles both `InterfacesAdded` and `PropertiesChanged` for `Device1`.
- Maintains in-memory `devices` dict and suppresses repeated output in compact mode.

## Dependencies
- `dbus`, GLib mainloop, `optparse`, `bluezutils`.

## Integration role
Primary scanner test utility for validating discovery behavior and filter effects.

## Risks
- Python 2 compatibility constructs (`unicode`) in printing path.
- Continuous run with no built-in stop command.

## Study notes
Good example of incremental device state merging from two signal sources.
