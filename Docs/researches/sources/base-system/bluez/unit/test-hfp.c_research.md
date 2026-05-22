# Research: `sources/base-system/bluez/unit/test-hfp.c`

## Purpose
Large protocol test harness for BlueZ HFP gateway (`hfp_gw`) and hands-free (`hfp_hf`) shared stack. Covers parser correctness, fragmented AT line handling, unsolicited indications, response/result parsing, and extensive Bluetooth SIG-style HF conformance flows (CIT/CLI/ECS/ENO/ICA/ICR/OCL/OCM/OCN/PSI/TCA/TRS/TWC).

## Important Symbols and Config
- Harness structs: `context`, `test_pdu`, `test_data`, `session`.
- Data-construction macros: `raw_pdu`, `type_pdu`, `frg_pdu`, `define_test`, `define_hf_test`.
- Core handlers:
  - GW side: `cmd_handler`, `prefix_handler`, command registration tests.
  - HF side: `hf_response_*`, `hf_*_result_handler`, unsolicited parsing tests.
- Session modeling macros:
  - `MINIMAL_SLC_SESSION(...)`
  - `FULL_SLC_SESSION(...)`
  These encode long scripted AG<->HF exchanges.
- Session callback surface (`hf_session_callbacks`):
  - readiness, indicator updates, operator/in-band updates
  - call lifecycle callbacks (`call_added/removed/status/line_id`).
- Extensive `main()` registration with dozens of `define_hf_test(...)` cases mapping to TS-style scenario IDs.

## Dependencies
- BlueZ shared HFP APIs: `src/shared/hfp.h`.
- BlueZ test harness: `src/shared/tester.h`.
- Utility helpers: `src/shared/util.h` (`util_memdup` etc.).
- GLib and Unix socketpair I/O for deterministic bidirectional script playback.

## Integration Role
- This is a major protocol conformance safety net for HFP behavior in both command parser and high-level HF call-state handling.
- Encodes realistic call-control sequencing and validates callback-level semantics that upper telephony integration depends on.
- Tests robustness to fragmented/partial/corrupted AT streams.

## Risks
- Very large scripted ASCII-PDU fixtures are difficult to maintain and easy to break when changing parser details.
- Many assertions branch by test name string; refactoring names can accidentally alter behavior.
- Complex session-step state machine (`context->session.step`) is powerful but fragile if callbacks reorder.

## Study Notes
- Start with `create_context`, `send_pdu`, and callback handlers to understand harness behavior.
- Then inspect `MINIMAL_SLC_SESSION` and `FULL_SLC_SESSION` macros before reading specific TS cases.
- Test intent is clearer when grouped by ID prefix (`ICA`, `TWC`, etc.) rather than reading registrations strictly top-to-bottom.
