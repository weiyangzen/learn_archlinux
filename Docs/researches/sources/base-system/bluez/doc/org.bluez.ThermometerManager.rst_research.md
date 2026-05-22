# File Research: sources/base-system/bluez/doc/org.bluez.ThermometerManager.rst

## Purpose
Documents `org.bluez.ThermometerManager1` watcher registration and intermediate-measurement control API.

## Important Symbols / Config
- Methods: `RegisterWatcher`, `UnregisterWatcher`, `EnableIntermediateMeasurement`, `DisableIntermediateMeasurement`.
- Primary error types: `InvalidArguments`, `NotFound`.

## Dependencies
- Consumes watcher objects implementing `org.bluez.ThermometerWatcher1`.
- Works with thermometer devices exposing `org.bluez.Thermometer1`.

## Integration Role
Coordinates subscription model for temperature events across one or more client agents.

## Risks
- Reference counting of intermediate-measurement consumers can be mishandled by clients.
- API age (2011) implies limited test coverage in modern stacks.

## Study Notes
- Disable call behavior depends on “last agent” semantics; multi-client systems must track ownership carefully.
