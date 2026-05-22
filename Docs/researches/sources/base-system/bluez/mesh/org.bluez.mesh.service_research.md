## Purpose
`org.bluez.mesh.service` is the D-Bus service activation descriptor for `org.bluez.mesh`.

## Important Symbols And Config
- `[D-BUS Service]`
- `Name=org.bluez.mesh`
- `Exec=/bin/false`
- `User=root`
- `SystemdService=dbus-org.bluez.mesh.service`

## Dependencies
- Depends on system D-Bus activation and systemd service indirection.
- Real daemon startup is delegated to systemd (`dbus-org.bluez.mesh.service`), not direct `Exec`.

## Integration Role
- Prevents direct process spawn by D-Bus (`/bin/false`) while still mapping the bus name to a systemd-managed unit.
- Part of deployment/integration packaging rather than runtime mesh logic.

## Risks And Edge Cases
- If systemd unit `dbus-org.bluez.mesh.service` is missing/misnamed, activation will fail.
- Running as `root` is expected for Bluetooth stack privileges; misconfiguration may break permissions or security assumptions.

## Study Notes
- Verify this file and the matching systemd unit stay synchronized during packaging changes.
- This file is tiny but critical for service discoverability on the system bus.

