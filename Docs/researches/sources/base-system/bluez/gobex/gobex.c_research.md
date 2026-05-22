# Research: sources/base-system/bluez/gobex/gobex.c

## Purpose
Core gobex engine: transport I/O loop, request queueing, pending-request tracking, request/response dispatch, SRM/SRMP negotiation, connection/authentication handling, and high-level OBEX operations.

## Important symbols/config
- Global debug state:
  - `guint gobex_debug`, parsed from `GOBEX_DEBUG` env with keys (`error`, `command`, etc.).
- Key structs:
  - `struct _GObex`: channel refs, RX/TX buffers/state, MTUs, SRM config, tx queue, handlers, pending request, connection/auth fields.
  - `struct pending_pkt`: queued packet metadata, timeout/callback state, cancellation/suspension/auth flags.
  - `struct req_handler`: opcode-dispatch entries.
- Transport constants:
  - default/min/max MTU, request timeouts, abort timeout, `FINAL_BIT`, invalid connection ID.
- Main flow functions:
  - TX path: `g_obex_send_internal()`, `enable_tx()`, `write_data()`.
  - RX path: `incoming_data()`, `read_stream()`/`read_packet()`, `g_obex_packet_decode()` integration.
  - Dispatch: `handle_response()` and `handle_request()`.
- SRM/SRMP:
  - `set_srm()`, `set_srmp()`, `setup_srm()`, `g_obex_srm_active()`, suspend/resume helpers.
- Authentication support:
  - digest generation (`digest_response()`), challenge parsing/response injection (`prepare_auth_rsp()`, `auth_challenge()`).
- Public APIs implemented here:
  - object lifecycle (`g_obex_new/ref/unref`), send/send_req/send_rsp/cancel, handler registration, suspend/resume.
  - high-level operations: connect/disconnect/setpath/mkdir/delete/copy/move/abort.
  - error mapping: `g_obex_strerror()`, `g_obex_errno_to_rsp()`.

## Dependencies
- GLib I/O channels, main loop, queues/lists, checksums, errors.
- Internal packet/header/apparam modules.
- POSIX errno values for response mapping.

## Integration role
- Central coordinator of the gobex subsystem. All request/response traffic and transfer extensions flow through this file.
- Provides both low-level extensibility (request handlers) and high-level convenience APIs.

## Risks
- State machine complexity is high; subtle interactions exist among pending request, SRM activation, suspend/resume, and callback reentrancy.
- Single-pending-request model with queue ordering is sensitive to edge cases (timeouts, aborts, disconnect during callback).
- Some decisions are implicit (e.g., silent drop of unexpected responses); debugging production issues depends heavily on debug logs.

## Study notes
- Packet transport mode (`G_OBEX_TRANSPORT_PACKET`) enables SRM by default; stream mode does not.
- Connection ID insertion is automatic for many requests after connect unless conditions require skipping.
- This file is the primary candidate for focused scenario tests (timeouts, auth challenge replay, SRM GET continuation, cancel during callback).
