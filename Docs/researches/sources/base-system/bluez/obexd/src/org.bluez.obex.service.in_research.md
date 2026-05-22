# Research: sources/base-system/bluez/obexd/src/org.bluez.obex.service.in

## Purpose
D-Bus service activation file template for `org.bluez.obex`.

## Important symbols/config
- `[D-BUS Service]` section with `Name=org.bluez.obex`.
- `Exec=@PKGLIBEXECDIR@/obexd`.
- `SystemdService=dbus-org.bluez.obex.service` link to systemd unit.

## Dependencies
- D-Bus service directory installation.
- systemd unit alias consistency.

## Integration role
Enables classic D-Bus activation and bridges to systemd-managed service when available.

## Risks
- Mismatch between D-Bus file and unit alias can cause activation failures.

## Study notes
- Complements `obex.service.in`; both must stay name/path aligned.
