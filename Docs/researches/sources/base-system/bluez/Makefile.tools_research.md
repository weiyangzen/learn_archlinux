# Research: sources/base-system/bluez/Makefile.tools

## Purpose
Automake fragment that defines CLI utilities, monitor tools, test binaries, deprecated tools, mesh utilities, and helper scripts.

## Important symbols/config
- Major conditional groups: `CLIENT`, `MONITOR`, `LOGGER`, `TESTING`, `TOOLS`, `MESH`, `DEPRECATED`, `READLINE`, `CUPS`, `BTPCLIENT`, `HID2HCI`.
- User-facing binaries include `bluetoothctl`, `btmon`, `l2ping`, `btattach`, `isotest`, mesh cfg tools, etc.
- Adds systemd units for logger and mpris proxy when enabled.
- Defines many noinst test/emulator utilities (`hciemu`-based testers).
- Maintains manpage sets via `man_MANS` and `manual_pages` accumulators.

## Dependencies
- Internal libs plus GLib/DBus/readline/json-c/ALSA/udev depending - Internal libs plus GLib/DBus/readline/json-c/ALSA/udev depending - ble definitions.

## Integration role
Represents operational and developer tooling surface around core daemons.

## Risks
- High target count increases maintenance overhead and stale-target risk.
- `DEPRECATED`/`EXPERIMENTAL` toggles can accidentally leak unstable tools into packages.

## Study notes
Good catalog for packaging splits (`main`, `tools`, `testing`, `deprecated`).
