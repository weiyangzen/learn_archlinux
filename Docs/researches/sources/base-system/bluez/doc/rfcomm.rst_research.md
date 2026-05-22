# File Research: sources/base-system/bluez/doc/rfcomm.rst

## Purpose
Manual page for `rfcomm(1)` utility that configures and controls RFCOMM TTY bindings.

## Important Symbols / Config
- Commands: `show`, `connect`, `listen`, `watch`, `bind`, `release`.
- Device selection with `-i`; security/connectivity flags `-A/-E/-S/-C`; linger support.
- `watch` auto-restarts listener subprocess when client disconnects.

## Dependencies
- Relies on kernel RFCOMM subsystem and local Bluetooth adapter state.

## Integration Role
Operational tool for serial-over-Bluetooth service setup, test, and troubleshooting.

## Risks
- `bind` does not establish immediate connection; misunderstanding causes false diagnostics.
- Command-executing listener modes can be abused if exposed in untrusted contexts.

## Study Notes
- Placeholder replacement `{}` in `listen/watch` command is useful for per-connection script hooks.
