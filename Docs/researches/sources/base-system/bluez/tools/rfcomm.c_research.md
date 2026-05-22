# Research: `sources/base-system/bluez/tools/rfcomm.c`

## Purpose
User utility for RFCOMM TTY lifecycle management and live connections (`bind/create`, `release`, `show`, `connect`, `listen`, `watch`).

## Important Symbols / Config
- Command table `command[]` maps aliases and handlers.
- Global options:
  - Local device selection (`-i`), raw tty mode (`-r`), auth/encryption/secure, central role, linger timeout.
- Device control via RFCOMM ioctls:
  - `RFCOMMCREATEDEV`, `RFCOMMRELEASEDEV`, `RFCOMMGETDEVLIST`, `RFCOMMGETDEVINFO`.
- Session commands:
  - `cmd_connect`: connect socket then map to `/dev/rfcommX` and monitor hangup.
  - `cmd_listen`: wait incoming connection, map TTY, optional run command with `{}` substitution.
  - `cmd_watch`: looped listen mode.
- Signal/poll handling uses `ppoll` and `__io_canceled` for controlled teardown.

## Dependencies
- BlueZ RFCOMM and HCI libs.
- POSIX termios/signal/poll/ioctl APIs.

## Integration Role
- Operational tool for binding Bluetooth RFCOMM channels into tty-like device nodes for serial-style workflows.

## Risks / Caveats
- Depends on kernel RFCOMM TTY support and device node paths; behavior varies by system packaging.
- Command execution path (`run_cmdline`) introduces child-process management complexity.
- Some operations retry/open device paths with fixed assumptions (`/dev/rfcommX`, `/dev/bluetooth/rfcomm/X`).

## Study Notes
- For control-plane behavior inspect create/release/list ioctl helpers.
- For runtime flow inspect `cmd_connect` and `cmd_listen` (signal handling + tty raw mode + release path).
