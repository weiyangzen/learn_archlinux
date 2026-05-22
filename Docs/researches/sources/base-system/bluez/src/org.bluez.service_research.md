# Research: `sources/base-system/bluez/src/org.bluez.service`

## Purpose
D-Bus service activation descriptor for `org.bluez`.

## Important Fields
- `Name=org.bluez`
- `Exec=/bin/false`
- `User=root`
- `SystemdService=dbus-org.bluez.service`

## Dependencies
Consumed by system D-Bus daemon and systemd integration.

## Integration Role
Delegates service activation to systemd (`SystemdService`) rather than directly launching bluetoothd via `Exec` (set to `/bin/false`).

## Risks
If systemd unit naming or integration is broken, D-Bus activation will fail.

## Study Notes
This is intentionally minimal and distribution-integration oriented.
