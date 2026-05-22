# Research: `sources/base-system/bluez/unit/test-gobex-packet.c`

## Purpose
Unit-test coverage for OBEX packet encode/decode primitives (`GObexPacket`) including packet creation, header extraction, on-demand body generation, error propagation, and varargs packet construction.

## Important Symbols and Config
- Static packet fixtures: `pkt_connect`, `pkt_put_action`, `pkt_put_body`, `pkt_put_long`, `pkt_nval_len`.
- Core APIs under test:
  - `g_obex_packet_new`, `g_obex_packet_free`
  - `g_obex_packet_decode`, `g_obex_packet_encode`
  - `g_obex_packet_get_header`, `g_obex_packet_add_body`
  - `g_obex_header_get_uint8`, `g_obex_header_get_bytes`
- Data ownership mode exercised via `G_OBEX_DATA_REF`.
- Negative-path assertions check `G_OBEX_ERROR_PARSE_ERROR` and callback failure propagation (`-EIO`).

## Dependencies
- GLib test framework (`g_test_*`, `g_assert_*`).
- BlueZ OBEX library headers: `gobex/gobex.h`, `gobex/gobex-packet.h`.
- Local helper `util.h` (`assert_memequal`).

## Integration Role
- Guards low-level OBEX wire framing correctness before higher-level header/apparam/message flows.
- Verifies byte-for-byte interoperability assumptions used by other OBEX tests and profiles.

## Risks and Gaps
- Focuses on deterministic happy paths plus a small set of parse/encoding failures; does not stress malformed multi-header packets broadly.
- Uses fixed-size output buffers (`255`); buffer-limit boundary permutations are limited.
- No concurrency/stream-fragmentation behavior covered (single-call decode/encode model).

## Study Notes
- `test_create_args` is especially useful for understanding OBEX varargs header assembly semantics.
- `test_encode_on_demand*` demonstrates packet body callback contract (positive length vs negative errno).
