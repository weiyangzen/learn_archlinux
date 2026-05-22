# Research: sources/base-system/bluez/test/test-nap

## Purpose
Registers a PAN Network Access Point (NAP) server on an adapter using `NetworkServer1`.

## Important symbols/config
- Service fixed to `nap`; bridge defaults to `tether` unless argument provided.
- Calls `server.Register(service, bridge)` and holds mainloop.

## Dependencies
- `dbus`, GLib mainloop, `bluezutils`, `optparse`.

## Integration role
Quick server-side PAN profile setup test.

## Risks
- No unregister/cleanup path on normal exit.
- Bridge name assumptions may not match host network configuration.

## Study notes
Minimal demonstration of PAN server registration API.
