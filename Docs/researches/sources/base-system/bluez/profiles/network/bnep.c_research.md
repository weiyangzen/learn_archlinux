# Research: `sources/base-system/bluez/profiles/network/bnep.c`

## Purpose
Implements BlueZ BNEP session plumbing for PAN client/server flows. It wraps kernel BNEP ioctls, negotiates setup messages, manages interface lifecycle (`bnep%d`), and performs bridge attach/detach for server mode.

## Important Symbols and Behavior
- `struct bnep`: per-session state (`GIOChannel`, src/dst roles, destination BDADDR, iface name, connect/disconnect callbacks, setup timeout/watch).
- `bnep_init` / `bnep_cleanup`: open/close global control socket `ctl` (`PF_BLUETOOTH`, `BTPROTO_BNEP`).
- `bnep_connadd` / `bnep_conndel`: kernel connection add/remove via `BNEPCONNADD`/`BNEPCONNDEL` ioctls.
- `bnep_if_up` / `bnep_if_down`: interface flags changes with `SIOCSIFFLAGS`.
- `bnep_connect`: initiates setup request and starts retry timeout (`CON_SETUP_TO=9s`, `CON_SETUP_RETRIES=3`).
- `bnep_setup_cb`: consumes setup response, validates `BNEP_SETUP_CONN_RSP`, upgrades session to watchdog mode, calls connect callback.
- `bnep_disconnect`: removes watch/channel, lowers iface, deletes kernel BNEP connection.
- `bnep_setup_decode`: validates request type and UUID sizes (16/32/128-bit forms), applies PAN role matrix rules.
- `bnep_server_add`: server-side setup path, with legacy fallback if kernel lacks `BNEP_SETUP_RESPONSE` feature.
- `bnep_add_to_bridge` / `bnep_del_from_bridge`: bridge membership via `SIOCBRADDIF` / `SIOCBRDELIF`.
- `bnep_send_unkown_rsp`: typo in API name is preserved and exported.

## Dependencies
- Kernel/userland Bluetooth headers: `bluetooth/bnep.h`, `l2cap.h`, `uuid.h`.
- Linux networking ioctls: `SIOCSIFFLAGS`, `SIOCBRADDIF`, `SIOCBRDELIF`.
- GLib main-loop primitives (`GIOChannel`, watches).
- BlueZ shared utilities (`timeout_add_seconds`, `get_be16/get_be32`, logging).

## Integration Role
- Used by `connection.c` for outgoing PANU session establishment.
- Used by `server.c` for incoming BNEP setup acceptance and bridge-bound interface creation.
- Serves as the lowest-level network profile module that touches kernel BNEP and interface/bridge mechanics.

## Risks and Observations
- Global `ctl` is process-wide mutable state; incorrect init/cleanup ordering can break all BNEP operations.
- Error path mixes transport/protocol/system failures into broad `-EIO`/`-ETIMEDOUT` in callbacks, reducing diagnosis granularity upstream.
- Bridge operations depend on correct `bridge` string; null/invalid bridge yields attach failures and connection rollback.
- Manual string truncation to 15 chars for iface/device names is safe but can hide unexpected renames.
- Function name typo (`bnep_send_unkown_rsp`) propagates API debt.

## Study Notes
- Client flow: `bnep_new` -> `bnep_connect` -> `bnep_setup_conn_req` -> `bnep_setup_cb` -> kernel `BNEPCONNADD` -> iface up.
- Server flow: `server.c` peeks setup request -> `bnep_server_add` decodes roles -> kernel add + bridge add + iface up.
- Legacy compatibility is explicit: if kernel cannot auto-handle setup response, userspace reads full setup payload and replies manually.
