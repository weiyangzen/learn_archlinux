# Research: `sources/base-system/bluez/unit/test-gobex-transfer.c`

## Purpose
Unit/integration-style GLib tests for OBEX transfer flows in BlueZ `gobex`: PUT/GET request and response paths, stream vs packet transport behavior, SRM/SRMP negotiation, suspend/resume, cancellation (`ABORT`), and connect+transfer sequencing.

## Important Symbols and Config
- Core packet fixtures: `put_req_*`, `put_rsp_*`, `get_req_*`, `get_rsp_*`, `conn_*`, `abort_req`, `unavailable_rsp`.
- Transfer callbacks/data providers:
  - `transfer_complete`, `conn_complete*`
  - `provide_data`, `provide_seq`, `provide_eagain`, `provide_seq_delay`, `abort_data`
  - receive validators `rcv_data`, `rcv_seq`, `rcv_data_delay`, `rcv_seq_delay`
- Request handlers: `handle_put*`, `handle_get*`, `handle_conn_rsp`, `handle_put_delay`.
- Test dimensions:
  - Transport: `SOCK_STREAM` and `SOCK_SEQPACKET`.
  - Session behavior: SRM enable/indicate, SRMP wait/wait-next, resume after `-EAGAIN`, `g_obex_suspend` / `g_obex_resume`.
  - Error/interrupt: explicit `g_obex_cancel_transfer`, abort packets, wrong connection-id response path.
- Main test registration (`g_test_add_func`) exposes a broad matrix: conn, put/get req/rsp, app params, delay/eagain, stream/packet, wait/wait-next, suspend/resume, and connected-session variants.

## Dependencies
- BlueZ OBEX API: `gobex/gobex.h` (`g_obex_put_req`, `g_obex_get_req`, `g_obex_put_rsp`, `g_obex_get_rsp`, `g_obex_connect`, `g_obex_suspend`, `g_obex_resume`, `g_obex_cancel_transfer`, packet helpers).
- GLib main loop + IO watches (`GMainLoop`, `GIOChannel`, `g_io_add_watch`, timers).
- Unit helpers from local `util.h` (`create_endpoints`, `test_io_cb`, `test_timeout`, `struct test_data`, buffer dump helpers).
- System I/O (`/dev/urandom`) for random-body streaming tests.

## Integration Role
- Verifies transfer-level contract compliance of `gobex` against expected on-wire packets.
- Serves as regression guard for tricky interoperability areas: SRM/SRMP semantics, packetized transport framing, delayed producer behavior, and cancellation race paths.
- Complements lower-level OBEX request tests (`test-gobex.c`) by focusing specifically on body transfer state machines.

## Risks
- Time-based assertions are aggressive (`1s` timers, delayed resume); can be flaky under heavy CI load.
- Heavy dependence on literal byte fixtures: protocol updates require synchronized fixture maintenance.
- Uses `/dev/urandom`; generally stable, but environment constraints can impact repeatability if sandboxed oddly.

## Study Notes
- Fastest way to understand file intent is to read `main()` registration list, then map each test name to one `struct test_data` fixture pair.
- `RANDOM_PACKETS` and `{ NULL, 0/-1 }` sentinel entries are central to understanding stream progression/termination expectations.
- SRM/SRMP behavior is distributed across `*_srm*`, `*_wait*`, and `*_wait_next*` fixture families.
