# Research: sources/base-system/bluez/unit/test-avdtp.c

## Purpose
Unit/integration-style protocol test harness for BlueZ AVDTP signaling. It emulates both initiator (client) and acceptor (server) behavior over a local `socketpair`, then verifies exact PDU byte sequences and state-machine outcomes for AVDTP 1.0 and 1.3 features.

## Important Symbols / Config
- `struct test_pdu`, `struct test_data`: per-test scripted packet sequence.
- Macros `raw_pdu`, `frg_pdu`, `define_test`: compactly build test vectors and register tests.
- `struct context`: owns `avdtp` session, SEP queue, fd/watchers, scripted offset, pending flags.
- SEP indication/cfm callbacks:
  - `sep_ind` / `sep_cfm` sets behavior for capability, config, open/start/suspend/close.
  - test behavior branches by `test_name` string (e.g., inject specific AVDTP error codes).
- Test entry points: `test_server`, `test_server_1_3`, `test_server_frg`, `test_client`, `test_client_1_3`, etc.
- `main`: registers a very large TP matrix (`/TP/SIG/SMG/*`, `/TP/SIG/FRA/*`, `/TP/SIG/SYN/*`).

## Dependencies
- GLib (`g_idle_add`, `GIOChannel`, asserts, string helpers).
- BlueZ shared/test infra: `src/shared/tester.h`, `queue`, `util`, logging.
- AVDTP unit API from `unit/avdtp.h`.
- POSIX sockets/fd IO (`socketpair`, `read`, `write`, `/dev/null` transport fd).

## Integration Role
- Validates AVDTP parser/state transitions against BTSIG TP-style byte traces.
- Exercises capability discovery, set/get configuration, stream open/start/suspend/abort/close, SEP limits, duplicate SEID handling, message fragmentation, and delay-reporting-related flows.
- Acts as regression net for protocol conformance and error mapping.

## Risks / Observations
- Heavy coupling to literal `test_name` string checks makes behavior brittle to renames.
- Massive inline PDU literals are hard to audit manually; subtle vector mistakes are easy.
- Asynchronous flow (`idle` + `GIO` callbacks) can complicate debugging if a sequence desynchronizes.

## Study Notes
- Start with `context_new` + `test_handler` + `send_pdu` to understand harness mechanics.
- Then inspect `discover_cb`, `sep_*_cfm`, and error-branch tests (`BI-*`) to map state-machine edges.
- Fragmentation coverage is concentrated in `/TP/SIG/FRA/*` with IMTU/OMTU 48.
