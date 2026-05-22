# Research: sources/base-system/bluez/tools/hci-tester.c

## Purpose
Comprehensive HCI conformance/regression test executable built on BlueZ `tester` framework, covering core commands, LE crypto/ECC, inquiry, BR/EDR connection flow, and advertising-state reset behavior.

## Important Symbols / Config
- `struct user_data`: per-test channels for upper tester (IUT) and lower tester.
- `test_hci` / `test_hci_local` macros register dual-controller vs single-controller tests.
- Pre/post lifecycle:
- `test_pre_setup()` opens user channels, resets controllers, reads BD_ADDR where needed.
- `test_post_teardown()` closes channels.
- Representative test areas:
- Core HCI reads (`READ_LOCAL_VERSION`, `READ_LOCAL_COMMANDS`, etc.).
- LE crypto (`LE_ENCRYPT` with RFC4493 vector, `LE_RAND`).
- LE ECC (`LE_READ_LOCAL_PK256`, `LE_GENERATE_DHKEY`) with local recomputation verification.
- Inquiry LIAC test.
- BR/EDR create-connection + disconnect teardown.
- Advertising reset test (`TP/DSU/BV-02-C`).

## Dependencies
- BlueZ shared modules: `hci`, `tester`, `ecc`, `util`.
- HCI type/opcode structures from `monitor/bt.h`.

## Integration Role
- Acts as protocol-level functional test suite for controller + stack behavior.

## Risks
- Heavily timing-dependent (`tester_wait`), sensitive to slower environments.
- Requires correct multi-controller setup for non-local tests.
- Event mask setup omissions in external changes can silently break subevent-driven tests.

## Study Notes
- Good reference for combining command status callbacks with asynchronous subevent registration.
