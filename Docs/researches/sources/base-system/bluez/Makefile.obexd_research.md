# Research: sources/base-system/bluez/Makefile.obexd

## Purpose
Automake fragment for OBEX daemon (`obexd`) build, plugin composition, and D-Bus/systemd integration.

## Important symbols/config
- Active under `if OBEX`.
- Installs session bus service file and optional systemd user unit/symlink.
- Declares built-in plugin set (`filesystem`, `bluetooth`, `opp`, `ftp`, `irmc`, `pbap`, `mas`, `mns`, optional `pcsuite`).
- Generates `obexd/src/builtin.h` via `obexd/src/genbuiltin`.
- Main target: `pkglibexec_PROGRAMS += obexd/src/obexd` with broad source graph (server + client modules).
- Optional `EXTERNAL_PLUGINS` adds `--export-dynamic`.

## Dependencies
- Internal libs (`libbluetooth-internal`, `gdbus`, `libshared-glib`), plus `GLIB`, `DBUS`, `ICAL`, optional ebook/edataserver libs.
- `SYSTEMD` adds compile flag and link dependency.

## Integration role
Separates OBEX stack lifecycle from core `bluetoothd` while still sharing infrastructure.

## Risks
- Plugin list/`@PLUGIN_PHONEBOOK@` template resolution errors can break builds.
- Service symlink install/uninstall hooks must match distro policy.

## Study notes
Key file for anyone modifying OBEX profile support or packaging `obexd` independently.
