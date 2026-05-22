# Research: sources/base-system/bluez/tools/bnep-tester.c

## Purpose
Minimal automated test harness for BNEP socket availability with powered emulated BR/EDR controller.

## Important Symbols and Config
- Test lifecycle: mgmt pre-setup, HCI emulation, power-on callback, teardown.
- Main test: `test_basic()` creates `PF_BLUETOOTH/SOCK_RAW/BTPROTO_BNEP` socket.
- Registration macro: `test_bnep(...)` uses `tester_add_full`.

## Dependencies
- BlueZ tester/mgmt/hciemu stack.
- GLib main loop via tester framework.

## Integration Role
- Sanity check for BNEP protocol path in CI-style emulator tests.

## Risks
- Narrow coverage: validates socket creation, not control/data plane semantics.
- Depends on emulator and mgmt initialization timing.

## Study Notes
- Uses same setup idioms as other BlueZ tester binaries (index events + `READ_INFO` verification).
