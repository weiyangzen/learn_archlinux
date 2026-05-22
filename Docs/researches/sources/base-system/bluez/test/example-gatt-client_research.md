# Research: sources/base-system/bluez/test/example-gatt-client

## Purpose
Simple GATT client that locates Heart Rate service/characteristics and subscribes to HR measurement notifications.

## Important Symbols / Config
- UUID constants for HR service, measurement, body sensor location, control point.
- Parses notification flags to print HR value, sensor contact status, energy expended.
- Uses `StartNotify`, `ReadValue`, and listens to PropertiesChanged.

## Dependencies
- `dbus`, `DBusGMainLoop`, `gi.repository.GLib`.

## Integration Role
- Consumer-side counterpart to `example-gatt-server`; validates server behavior and notify flow.

## Risks / Caveats
- Assumes one matching HR service and simplistic characteristic matching.
- Minimal error recovery; exits if service removed.

## Study Notes
Good practical decoding example for standard Heart Rate Measurement payload semantics.
