# Research: sources/base-system/bluez/emulator/server.c

## Purpose
Socket server frontend (UNIX and TCP) that accepts emulator clients and binds each connection to a new `btdev` instance; parses H4 packets and returns controller output.

## Important Symbols / Config
- `struct server` (type/id/listen fd) and per-connection `struct client` parsing state.
- Packet parser in `client_read_callback` supports command, ACL, SCO, ISO H4 packet types.
- Accept callback maps `server_type` to `btdev_type`; monitor type skips btdev creation.
- Open helpers: `open_unix`, `open_tcp` and registration with shared mainloop.

## Dependencies
- `btdev`, `mainloop`, Bluetooth HCI headers, UNIX/TCP socket APIs.

## Integration Role
Network/IPC-accessible emulator interface used by `btvirt` server modes (`-s`, `-t`).

## Risks
- Fixed `server->id` values (`0x42`/`0x43`) can reduce uniqueness assumptions.
- Parser state machine depends on complete framing; malformed streams may desync.
- Minimal backpressure handling in send path (`sendmsg` errors ignored).

## Study Notes
- Monitor server path (`SERVER_TYPE_MONITOR`) intentionally omits `btdev` hookup.
