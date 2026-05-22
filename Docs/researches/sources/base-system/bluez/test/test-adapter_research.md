# Research: sources/base-system/bluez/test/test-adapter

## Purpose
Command-line utility to inspect and modify `Adapter1` properties and list available adapters.

## Important symbols/config
- Commands: `address`, `list`, `name`, `alias`, `powered`, `pairable`, `pairabletimeout`, `discoverable`, `discoverabletimeout`, `discovering`.
- Adapter selected via `bluezutils.find_adapter(dev_id)`.
- Writes properties using `org.freedesktop.DBus.Properties.Set` with typed booleans/uint32.

## Dependencies
- `dbus` system bus, `optparse`, local `bluezutils`.

## Integration role
Administrative helper for adapter state setup during tests.

## Risks
- No safeguard against disruptive state changes (`Powered off`, discoverability toggles).
- Uses deprecated/legacy command-style script patterns.

## Study notes
Useful pre-flight tool before discovery/pairing scenarios.
