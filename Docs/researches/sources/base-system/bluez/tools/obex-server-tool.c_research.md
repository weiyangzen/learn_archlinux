# Research: `sources/base-system/bluez/tools/obex-server-tool.c`

## Purpose
Simple OBEX server test tool handling incoming `CONNECT`, `PUT`, and `GET` requests over UNIX or Bluetooth transports.

## Important Symbols / Config
- Global state: `main_loop`, `clients` (list of active `GObex` instances).
- CLI options mirror client tool (`--bluetooth/--unix`, `--channel`, packet/stream, MTUs, `--root`).
- Request handlers:
  - `handle_connect`: returns success response.
  - `handle_put`: stores incoming file by OBEX `Name` header.
  - `handle_get`: serves file content by OBEX `Name` header.
- Listener setup:
  - `unix_listen`, `bluetooth_listen` (RFCOMM/L2CAP based on channel/packet mode).

## Dependencies
- BlueZ `gobex` + `btio`.
- GLib main loop and POSIX socket/file APIs.

## Integration Role
- Standalone endpoint for exercising OBEX request/response logic and transport integration.

## Risks / Caveats
- Uses client-supplied filename directly (`open(name, ...)`) which is unsafe for untrusted peers.
- Low security Bluetooth defaults; intended for dev/test.
- Minimal resource governance (single-process, simple list management).

## Study Notes
- `transport_accept` centralizes per-client OBEX initialization.
- `option_root` with `chdir` is the main containment mechanism for local testing.
