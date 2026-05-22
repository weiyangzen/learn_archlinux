# Research: `sources/base-system/bluez/tools/obex-client-tool.c`

## Purpose
Interactive OBEX client test utility supporting UNIX socket or Bluetooth transports and basic OBEX operations (`connect`, `put`, `get`).

## Important Symbols / Config
- Runtime state: `GMainLoop *main_loop`, `GObex *obex`.
- CLI transport options:
  - `--bluetooth` or `--unix` (default via reverse option flag).
  - `--destination`, `--source`, `--channel`.
  - `--packet` vs `--stream`; MTU overrides (`--input-mtu`, `--output-mtu`).
- REPL commands table (`commands[]`): `help`, `exit`, `connect`, `put`, `get`.
- Transfer callbacks:
  - `put_data_cb`, `get_data_cb`, `transfer_complete`.
- Connection helpers:
  - `rfcomm_connect`, `l2cap_connect`, `unix_connect`.

## Dependencies
- BlueZ `gobex` and `btio` libraries.
- GLib main loop and GNU readline for interactive shell.

## Integration Role
- Manual client-side OBEX protocol exerciser for validating transport and file-transfer paths.

## Risks / Caveats
- Minimal validation for filenames/paths; can overwrite destination files.
- REPL parses shell args but has limited error recovery.
- Security level fixed to low in btio options, suitable for testing but not hardening.

## Study Notes
- Good entry point for understanding `g_obex_*_req` async flow.
- Pair with `obex-server-tool.c` for local loopback testing.
