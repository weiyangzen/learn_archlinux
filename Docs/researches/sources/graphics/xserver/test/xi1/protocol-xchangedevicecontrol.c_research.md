# Research: sources/graphics/xserver/test/xi1/protocol-xchangedevicecontrol.c

Source group: `group-022529-2823f8e837c6`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/graphics/xserver/test/xi1/protocol-xchangedevicecontrol.c`

### Purpose
Protocol-level XI1 test for `ChangeDeviceControl` request parsing/validation. It focuses on negative-path request length handling for both normal and byte-swapped clients.

### Important symbols / configuration
- `#undef NDEBUG`: forces `assert()` checks active in test builds.
- `DECLARE_WRAP_FUNCTION(WriteToClient, ...)` + `wrapped_WriteToClient = reply_ChangeDeviceControl`:
  intercepts server replies to validate reply structure.
- `reply_ChangeDeviceControl(...)`:
  byte-swaps reply header fields when `client->swapped`, then runs `reply_check_defaults(...)`.
- `request_ChangeDeviceControl(...)`:
  runs both `ProcXChangeDeviceControl` and `SProcXChangeDeviceControl`, asserting expected error code.
- `test_ChangeDeviceControl()`:
  constructs malformed requests and expects `BadLength` for:
  1. missing control struct,
  2. `DEVICE_RESOLUTION` payload,
  3. `DEVICE_ENABLE` payload.
- `protocol_xchangedevicecontrol_test()`:
  exposes test entrypoint list to harness.

### Dependencies
- X11/Xorg protocol headers: `X.h`, `Xproto.h`, `XIproto.h`.
- Server internals: `inputstr.h`, `chgdctl.h`.
- Test harness helpers: `protocol-common.h` (`init_simple`, `request_init`, `init_client`, `reply_check_defaults`, `dbg`, wrapper machinery).
- External globals: `client_window` (declared), `client_request` (local static copy used for dispatch).

### Integration role
Part of XI1 protocol conformance checks in X server tests. It validates request decoder robustness (especially length checking and swapped-endian path) rather than device-control functional behavior.

### Risks / gaps
- Explicit TODOs indicate incomplete coverage:
  - reply `status` not validated,
  - `errorValue` not checked,
  - swapped payload fields in type-specific control structs are not fully swapped,
  - no positive/functional success-path assertions.
- Buffer declaration `static unsigned char *data[4096]` is unusual for raw request storage (array of pointers, not bytes); works only if test harness usage tolerates this cast/layout, but it is fragile and confusing.
- Test currently proves mostly “reject malformed length” behavior, leaving semantic correctness unverified.

### Study notes
- Compare with other XI1 protocol tests to see expected pattern for full swap handling of variable control payloads.
- Follow `ProcXChangeDeviceControl` / `SProcXChangeDeviceControl` in server code to map exact length rules per control type.
- Add a valid request case and assert reply status to turn this from smoke-negative test into stronger protocol coverage.

