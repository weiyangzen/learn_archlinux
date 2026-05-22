# Research: sources/base-system/bluez/tools/l2cap-tester.c

## Purpose
`l2cap-tester.c` is BlueZ’s automated L2CAP socket regression suite. It validates BR/EDR, LE, LE 5.2 PHY modes, and Enhanced Credit-Based Flow Control behaviors through emulated HCI peers and mgmt orchestration.

## Important symbols and configuration
- Core state types:
  - `struct test_data`: mgmt + hciemu handles, sockets, IDs, PHY expectations, timestamp state.
  - `struct l2cap_data`: full scenario descriptor (PSM/CID, mode/MTU/MPS/credits, expected pdus/errors, security IO/pin, timestamp options, PHY set/get, defer/close toggles).
- Harness macros:
  - `test_l2cap`, `test_l2cap_bredr`, `test_l2cap_le`, `test_l2cap_le_52`.
- Setup flow:
  - mgmt index/read callbacks + `setup_powered_client/server`.
  - optional SSP and PIN mgmt event handlers (`user_confirm_request_callback`, `pin_code_request_callback`).
- Data-path and validation helpers:
  - `create_l2cap_sock`, `connect_l2cap_sock`, `check_mtu`, `check_phys`, `l2cap_read_data`, `l2cap_write_data`.
  - timestamp validation via `l2cap_tx_timestamping` and `tx_tstamp_data`.
- Test fixture breadth:
  - static scenario constants for BR/EDR, LE, ext-flowctl, ATT/EATT, rejection/invalid PDUs, 32k payload transfers, socket close races, multi-socket behavior, and PHY reconfiguration.
- Matrix size:
  - `main()` registers ~99 test entries.

## Dependencies
- BlueZ interfaces: `bluetooth/l2cap.h`, `bluetooth/mgmt.h`.
- Emulator modules: `emulator/bthost.h`, `emulator/hciemu.h` and monitor protocol definitions `monitor/bt.h`.
- Shared testing/mgmt utilities: `src/shared/tester.h`, `src/shared/mgmt.h`, `src/shared/util.h`.
- GLib event loop (`GIOChannel` watches).

## Integration role in repository
- Primary coverage for L2CAP socket semantics under emulated controller conditions.
- Exercises security pairing edge cases (SSP/PIN), control-plane signaling correctness, and packetization/credit flow behavior.
- Provides expected behavior reference for socket PHY operations and timestamp support capability checks.

## Risks and maintenance concerns
- Large fixture surface area means high drift risk when kernel/socket semantics evolve.
- Async interactions between mgmt events, HCI hooks, and GLib watches can yield nondeterministic failures if timings shift.
- Some tests depend on precise ordering of advertising/scanning callbacks and command hooks.

## Study notes
- Read order:
  1. `struct l2cap_data` fields and representative fixtures.
  2. `test_connect`, `test_server`, `test_connect_2`, `test_close_socket` flows.
  3. `main()` registration blocks by transport type.
- When triaging failures, first classify path: BR/EDR vs LE vs ext-flowctl; then inspect expected error/PDU fields in its fixture.
