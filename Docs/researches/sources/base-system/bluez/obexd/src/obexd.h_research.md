# Research: sources/base-system/bluez/obexd/src/obexd.h

## Purpose
Common daemon-wide declarations for plugin control, manager lifecycle, runtime options, and OBEX profile bit flags.

## Important symbols/config
- Service bit flags: `OBEX_OPP`, `OBEX_FTP`, `OBEX_BIP`, `OBEX_PBAP`, `OBEX_IRMC`, `OBEX_PCSUITE`, `OBEX_SYNCEVOLUTION`, `OBEX_MAS`, `OBEX_MNS`.
- APIs: `plugin_init/cleanup`, `manager_init/cleanup`, option getters, D-Bus connection helpers.

## Dependencies
- dbus types and implementations in `main.c`, `plugin.c`, `manager.c`.

## Integration role
Acts as shared control-plane header for starting/stopping major obexd subsystems.

## Risks
- Bitmask expansion must stay coordinated with service registration and transport filtering logic.

## Study notes
- Central place to discover externally visible daemon subsystems.
