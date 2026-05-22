# Research: `sources/base-system/bluez/unit/test-gobex.c`

## Purpose
Comprehensive unit tests for generic OBEX client/session behavior (not transfer-body centric): connect/disconnect, request sending/response parsing, timeout handling, cancellation, on-demand body production, auth challenge flow, setpath/mkdir/delete/copy/move verbs, and basic object lifecycle checks.

## Important Symbols and Config
- Packet fixtures: `pkt_connect_*`, `pkt_disconnect_*`, `pkt_unauth_rsp`, `pkt_auth_req`, setpath/mkdir/delete/copy/move fixtures, malformed packet fixtures (`pkt_nval_*`).
- Core orchestration helpers:
  - `send_req`, `send_connect`, `recv_and_send`, `rcv_data`
  - callbacks `connect_rsp`, `nval_connect_rsp`, `timeout_rsp`, `req_done`, `req_complete`
- Cancellation paths:
  - immediate: `test_cancel_req_immediate`
  - delayed with server-side abort handshake: `test_cancel_req_delay*`, `cancel_server`.
- Negative cases:
  - malformed connect responses (`test_send_nval_connect_req_*`)
  - timeout request paths (`test_send_connect_req_timeout_*`)
  - unexpected packet receive -> disconnect parse error (`test_recv_unexpected`)
  - producer failure (`get_body_data_fail`).
- Main registration groups:
  - lifecycle (`null_io`, `basic`, `ref_unref`)
  - transport send/receive/connect tests
  - cancel tests
  - high-level OBEX verbs and auth.

## Dependencies
- BlueZ OBEX layer (`gobex/gobex.h`) including request APIs and packet constructors/encoders.
- GLib event and IO primitives.
- Local test utility layer (`util.h`) for endpoint creation, timeout helper, test data container.

## Integration Role
- Acts as baseline functional and robustness coverage for `gobex` control-plane behavior.
- Guards parser behavior, timeout mapping, and request cancellation semantics used by upper profile code.
- Provides transport parity checks between stream and seqpacket socket behavior.

## Risks
- Literal packet expectations make tests sensitive to implementation-level serialization changes.
- Timeout-based tests can intermittently fail in slow environments.
- Error expectation logic is tight (`G_OBEX_ERROR_*` exact mapping); useful but brittle against intentional domain/error refactors.

## Study Notes
- Treat this file as the OBEX control-plane counterpart to `test-gobex-transfer.c`.
- The quickest structural map is: `send_connect*` family (request/response parsing), then `test_*verb` family for high-level API coverage.
- `cancel_server` is a key race/correctness scenario for request abort behavior.
