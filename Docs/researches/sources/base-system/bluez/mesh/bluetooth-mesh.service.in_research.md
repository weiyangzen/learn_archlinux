# Research: sources/base-system/bluez/mesh/bluetooth-mesh.service.in

## Purpose
Systemd unit template for launching `bluetooth-meshd` as a D-Bus-activated service.

## Important symbols/config
- `Type=dbus`, `BusName=org.bluez.mesh`.
- Exec: `@PKGLIBEXECDIR@/bluetooth-meshd`.
- Hardened flags: `ProtectHome=true`, `ProtectSystem=full`, `LimitNPROC=1`.
- Restart policy: `on-failure`, `RestartSec=5s`.

## Dependencies
- Requires `/sys/class/bluetooth` presence.
- Depends on installed D-Bus service alias and system target `bluetooth.target`.

## Integration role
Runtime supervisor and startup policy for mesh daemon process.

## Risks
- Incorrect pkg path substitution breaks startup.
- Hardening may require storage path permissions to be explicitly correct.

## Study notes
Pair with `main.c` argument defaults and storage path handling.
