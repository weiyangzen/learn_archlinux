# Research: sources/base-system/bluez/obexd/client/bluetooth.c

## Purpose
Implements Bluetooth transport backend for OBEX client sessions, including SDP discovery fallback, RFCOMM/L2CAP connect flow, packet MTU probing, and SDP attribute exposure.

## Important symbols/config
- Transport constants:
  - `BT_RX_MTU`/`BT_TX_MTU` both `32767`.
- Session model: `struct bluetooth_session` stores source/destination BDADDR, port, SDP session/record, GIO channel, callback context.
- Connection flow:
  - `bluetooth_connect()` allocates session, parses addresses, calls `session_connect()`.
  - `session_connect()` chooses direct channel/PSM connect if port known, otherwise async SDP search (`service_connect` + callbacks).
  - `search_callback()` parses SDP responses, extracts RFCOMM channel or PSM, caches matching `sdp_record`.
- Transport API implementation (`struct obc_transport bluetooth`):
  - `.connect`, `.disconnect`, `.getpacketopt`, `.getattribute`.
- Attribute retrieval:
  - `bluetooth_getattribute()` supports profile version (`SDP_ATTR_PFILE_DESC_LIST`) and arbitrary SDP data lookup.

## Dependencies
- BlueZ Bluetooth stack: `btio`, `sdp`, RFCOMM/L2CAP primitives.
- GLib main loop watchers for async SDP I/O.
- Transport registry (`transport.c`).

## Integration role
Registered as transport named `"Bluetooth"`; `session.c` currently hardcodes this transport for client sessions.

## Risks
- `static guint id` monotonic session IDs are process-local and non-persistent.
- SDP parsing picks first matching port; multi-record ambiguity handling is minimal.
- Security level is low (`BT_IO_SEC_LOW`) for connection setup.

## Study notes
- Port heuristic: values `>31` treated as PSM (L2CAP), otherwise RFCOMM channel.
- On failures, callbacks receive synthesized `OBC_BT_ERROR` with generic service-record message.
