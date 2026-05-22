# Research: `sources/base-system/bluez/tools/rfcomm-tester.c`

## Purpose
Automated RFCOMM socket integration tests built on BlueZ emulation framework (`hciemu`, `bthost`, shared tester harness).

## Important Symbols / Config
- `struct test_data`: per-test context (mgmt, emu instance, IO watch IDs, transfer counters).
- Scenario descriptors:
  - `struct rfcomm_client_data` and `struct rfcomm_server_data`.
  - Static cases for success, close, refused connection, send/read, large 32k payload.
- Pre-setup pipeline:
  - Mgmt init, read index list, spawn hciemu, verify read info.
  - Client/server power setup helpers.
- Test flows:
  - Client path: `test_connect`, nonblocking connect, optional write/read hooks.
  - Server path: `test_server`, listen/accept and bthost-initiated RFCOMM connect.
- Data integrity checks through channel hooks (`client_hook_func`, `server_hook_func`).
- `test_rfcomm` macro registers each case with lifecycle hooks.

## Dependencies
- BlueZ emulator stack (`monitor/bt.h`, `emulator/*`).
- Shared mgmt + tester infrastructure.
- GLib IO channels/watchers.

## Integration Role
- Regression suite for kernel/userspace RFCOMM behavior, including payload transfer and error handling semantics.

## Risks / Caveats
- Timing-sensitive async IO callbacks can create flaky behavior under overloaded environments.
- Assumes emulator and tester infrastructure are available and consistent with kernel behavior.
- Large data test (`32k`) validates chunking but can expose buffering race regressions.

## Study Notes
- Start from `main()` registration list to see intended coverage.
- Investigate failures by matching scenario struct and callback chain (`rc_connect_cb`, hooks, watch lifecycle).
