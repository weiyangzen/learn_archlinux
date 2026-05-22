# Research: sources/base-system/bluez/obexd/src/obex.service.in

## Purpose
Systemd unit template for launching OBEX daemon as a D-Bus-activated service.

## Important symbols/config
- `Type=dbus`, `BusName=org.bluez.obex`.
- `ExecStart=@PKGLIBEXECDIR@/obexd` (configure-time substitution).
- Install alias `dbus-org.bluez.obex.service`.

## Dependencies
- systemd unit processing.
- Matching D-Bus service name and installed binary path.

## Integration role
Provides service manager integration for daemon startup/lifecycle under systemd.

## Risks
- Incorrect `@PKGLIBEXECDIR@` substitution breaks activation.

## Study notes
- Minimal unit; relies on D-Bus ownership for readiness.
