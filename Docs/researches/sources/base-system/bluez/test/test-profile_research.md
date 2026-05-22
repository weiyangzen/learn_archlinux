# Research: sources/base-system/bluez/test/test-profile

## Purpose
Generic custom profile registration tool implementing `org.bluez.Profile1` callbacks and exposing registration options.

## Important symbols/config
- `Profile` methods: `NewConnection`, `RequestDisconnection`, `Release`, `Cancel`.
- Captures passed fd from `NewConnection` and prints selected properties.
- CLI options include UUID/path/name/role/autoconnect/PSM/channel/service record/service class.
- Registers through `ProfileManager1.RegisterProfile`.

## Dependencies
- `dbus`, `dbus.service`, GLib, `optparse`, `uuid`, `os`.

## Integration role
Flexible harness for testing arbitrary RFCOMM/L2CAP profile registration and connection callback flows.

## Risks
- Single fd tracking field (`self.fd`) limits multi-connection handling.
- Manual cleanup only on disconnection callback.

## Study notes
Useful swiss-army script when validating custom SDP/profile registration combinations.
