# Research: `sources/base-system/bluez/unit/test-gattrib.c`

## Purpose
Behavioral unit tests for legacy `GAttrib` ATT wrapper API: refcount lifecycle, channel access, request/response send flow, cancellation semantics, registration filtering, and MTU buffer resizing.

## Important Symbols and Config
- `DEFAULT_MTU` set to `23`; transport emulated with `socketpair(AF_UNIX, SOCK_SEQPACKET)`.
- Main harness structs:
  - `struct context` (loop + client/server channels + `GAttrib`)
  - `struct test_pdu`, `struct expect_response`, `struct result_data`
- Key test callbacks:
  - `test_client` (server-side wire validator/responders)
  - `result_canary` (captures completion payload)
  - `notify_canary_expect` (register/unregister filtering assertions)
- Registration scenarios explicitly verify opcode/handle filtering with:
  - `GATTRIB_ALL_REQS`, `GATTRIB_ALL_HANDLES`
  - specific opcode `ATT_OP_HANDLE_IND` and handle `0x0014`.

## Dependencies
- GLib (`GMainLoop`, GIO watch, unit test APIs).
- BlueZ legacy ATT/GAttrib APIs (`attrib/att.h`, `attrib/gattrib.h`).
- Shared utility/log helpers (`util_hexdump`, `__btd_log_init`).

## Integration Role
- Protects old `GAttrib` compatibility surface still used by parts of BlueZ/userspace tooling.
- Ensures event lifecycle invariants (cancellation, callback routing) across asynchronous ATT traffic.

## Risks and Gaps
- Uses local loopback sockets only; no transport-level timing jitter or packet fragmentation scenarios.
- Registration tests validate representative opcodes/handles but not large subscription tables.
- Minimal negative coverage for malformed inbound payloads beyond selected indication examples.

## Study Notes
- `test_cancel` is the best reference for distinguishing cancel-before-send vs cancel-after-send behavior.
- `test_buffers` documents practical MTU constraints (`5` rejected, `255` accepted in this harness).
