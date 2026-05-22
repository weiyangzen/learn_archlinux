# Research: sources/base-system/bluez/unit/test-sdp.c

## Purpose
Comprehensive SDP server protocol test harness validating Service Search, Service Attribute, Service Search Attribute, browse flows, continuation-state handling, and SDP Data Element extraction.

## Important Symbols / Config
- PDU fixture model: `struct sdp_pdu` + macros `raw_pdu`, `raw_pdu_cont`.
- Test registration macros: `define_ss`, `define_sa`, `define_ssa`, `define_brw`, `define_rob` with per-suite MTU defaults.
- Context engine (`struct context`): socketpair client/server loop with continuation data bookkeeping (`cont_data`, `cont_size`, `pdu_offset`).
- Event handlers: `server_handler` feeds `handle_internal_request`; `client_handler` validates response bytes and continuation fragments.
- Service DB population helpers: `register_serial_port`, `register_object_push`, `register_hid_keyboard`, multiple `register_file_transfer` inserts.
- DE extraction suite via `define_test_de_attr` and `test_sdp_de_attr` (TEXT/URL/NIL/BOOL/INT/UINT incl. 128-bit).
- Massive catalog of conformance-like vectorized requests/responses under `/TP/SERVER/*`.

## Dependencies
- Bluetooth SDP libraries (`bluetooth/sdp.h`, `sdp_lib.h`) and BlueZ daemon internals (`src/sdpd.h`).
- Shared tester/util, GLib I/O channels/watchers, UNIX socketpair and writev.
- Logging init via `__btd_log_init`.

## Integration Role
- High-value regression suite for SDP daemon request parsing and response construction.
- Ensures correct continuation-state mechanics and byte-accurate protocol behavior across many normative scenarios.
- Validates attribute element parsing helper (`sdp_extract_attr`) independently.

## Risks
- Very large static fixtures are hard to audit and maintain; high chance of copy/paste or stale-vector errors.
- Byte-for-byte expected responses tightly couple to record database composition/order.
- Coverage is broad but deterministic; malformed/fuzzed payload robustness beyond fixtures is limited.

## Study Notes
- Good starting point for understanding internal SDP request/response framing in BlueZ.
- Context progression (`pdu_offset += 2`) encodes strict req/rsp pairing model; continuation mechanics are explicitly observable.
