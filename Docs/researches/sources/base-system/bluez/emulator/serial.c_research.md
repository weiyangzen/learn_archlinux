# Research: sources/base-system/bluez/emulator/serial.c

## Purpose
Creates PTY-backed HCI command emulator endpoint mapped to a `btdev`, allowing tools to interact with emulated controller through a pseudo-serial device.

## Important Symbols / Config
- `open_pty`: allocates PTY (`posix_openpt`), prints slave path, creates `btdev` by selected serial type.
- I/O callbacks: `serial_read_callback` parses H4 command frames, `serial_write_callback` emits responses.
- Reopen-on-hangup behavior: EPOLLHUP/ERR triggers `open_pty` again.

## Dependencies
- `btdev`, `mainloop`, POSIX PTY and EPOLL APIs.

## Integration Role
Alternative transport endpoint for emulator clients that expect serial-like HCI access.

## Risks
- Parser currently handles only `HCI_COMMAND_PKT`; ACL/SCO/ISO from peer are unsupported here.
- Reopen path can leak higher-level session state expectations for clients.

## Study Notes
- Useful for bridging into external test tools that operate on tty devices.
