# Research: sources/base-system/bluez/test/test-hfp

## Purpose
Hands-Free Profile (HF) test profile implementing `Profile1` and basic Service Level Connection (SLC) AT command flow; optionally listens for SCO audio.

## Important symbols/config
- Feature bitmasks for HF and AG capabilities.
- `HfpConnection` manages AT command sequencing (`AT+BRSF`, `AT+BAC`, `AT+CIND`, `AT+CMER`, `AT+CHLD`).
- `HfpProfile.NewConnection()` receives file descriptor and peer feature/version props.
- Optional SCO socket setup when Python Bluetooth socket constants are available.

## Dependencies
- `dbus`, `dbus.service`, GLib/gobject + `glib` module, sockets, OS fd I/O.

## Integration role
Protocol-level interoperability test for HFP connection establishment and control channel handling.

## Risks
- String parsing of AT responses is simplistic.
- Uses legacy `glib` APIs and direct fd handling; fragile on portability.

## Study notes
Useful to understand expected HFP SLC sequence and feature negotiation logic.
