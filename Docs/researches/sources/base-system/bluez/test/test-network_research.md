# Research: sources/base-system/bluez/test/test-network

## Purpose
Connects to remote PAN service (`panu` by default) through `org.bluez.Network1` and later disconnects.

## Important symbols/config
- Inputs: device address and optional service.
- Supports compatibility invocation style where first arg may be literal `connect`.
- `network.Connect(service)` returns created network interface name.

## Dependencies
- `dbus`, `time`, `bluezutils`, `optparse`.

## Integration role
Client-side PAN connectivity smoke test.

## Risks
- Uses legacy `org.bluez.Manager` interface object (unused for logic, potentially stale API reference).
- Sleeps for long fixed duration unless interrupted.

## Study notes
Straightforward way to validate basic PAN connection path and interface allocation.
