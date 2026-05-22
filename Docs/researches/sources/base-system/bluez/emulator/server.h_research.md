# Research: sources/base-system/bluez/emulator/server.h

## Purpose
Public API for launching and stopping emulator socket servers.

## Important Symbols / Config
- `enum server_type`: BREDRLE, BREDR, LE, AMP, MONITOR.
- APIs: `server_open_unix`, `server_open_tcp`, `server_close`.

## Dependencies
- `stdint.h`.

## Integration Role
Used by `main.c` to expose emulator instances over local sockets and loopback TCP.

## Risks
- No explicit client/session management surfaced at API level.

## Study Notes
- Actual protocol handling lives in `server.c`; header is a thin launcher contract.
