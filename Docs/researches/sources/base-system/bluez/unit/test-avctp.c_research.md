# Research: `sources/base-system/bluez/unit/test-avctp.c`

## Purpose
Implements AVCTP unit/integration-style tests using socketpair-backed sessions and GLib tester framework to validate non-fragmented message handling and basic command/response paths.

## Important symbols and configuration
- Test context: `struct context` with `avctp` session, side-channel fd, source/process IDs, and scripted PDU list.
- Test data macros: `raw_pdu(...)`, `define_test(...)` for compact vector definitions.
- Flow primitives:
  - `create_context()` creates socketpair and AVCTP session.
  - `send_pdu()` injects scripted packet into peer fd.
  - `test_handler()` validates received packet against expected scripted bytes.
- Callback checks:
  - `handler()` validates inbound vendor command frame fields.
  - `handler_response()` validates rejected response code (`0x0a`).

## Dependencies
- BlueZ tester framework (`src/shared/tester.h`), util/log helpers, and AVCTP API.
- Relies on GLib main loop and Unix socketpair with `SOCK_SEQPACKET`.

## Integration role
Regression safety net for AVCTP control channel behavior; acts as protocol-level verification independent of full Bluetooth stack.

## Risks and edge cases
- Coverage is narrow (mainly non-fragmented/basic cases); does not deeply exercise browsing channel, request timeout paths, or uinput behavior.
- Assertions are strict and abortive; useful for CI but less diagnostic for nuanced failure modes.

## Study notes
- Existing tests are good templates for adding malformed/fragmented packet cases.
- Monitor tracing via `tester_monitor` provides packet-level visibility when debugging failures.
