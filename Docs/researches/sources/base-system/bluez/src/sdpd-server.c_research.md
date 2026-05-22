# Research: sources/base-system/bluez/src/sdpd-server.c

## Purpose
Bootstraps and runs SDP server sockets (Bluetooth L2CAP and optional UNIX compatibility socket), accepts sessions, and forwards PDUs to request handlers.

## Important symbols/config
- Startup/shutdown APIs: `start_sdp_server`, `stop_sdp_server`.
- Socket setup: `init_server(mtu, central, compat)`.
- Event handlers: `io_accept_event` for connection acceptance and `io_session_event` for per-session packet handling.
- Global socket/watch state: `l2cap_sock`, `unix_sock`, `l2cap_id`, `unix_id`.

## Dependencies
- BlueZ SDP bootstrap functions (`register_public_browse_group`, `register_server_service`).
- Request path: `handle_request`, `sdp_svcdb_collect_all`, `sdp_cstate_cleanup`.
- GLib I/O watches.

## Integration role
Acts as transport-facing shell around protocol/database layers.

## Risks
- Early-return failures during setup can leave partially initialized sockets unless caller handles teardown sequence.
- Compatibility UNIX socket enabled only when `SDP_SERVER_COMPAT` flag is set.

## Study notes
- Session handler peeks header first, then reads full PDU length and defers length validity response to request parser.
