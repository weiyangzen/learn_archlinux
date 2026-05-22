# Research: `sources/base-system/bluez/tools/mesh-tester.c`

## Purpose
Controller/management API test program for mesh-related mgmt operations using BlueZ emulation (`hciemu`, `bthost`). It validates mgmt command responses, events, and expected HCI command side effects.

## Important symbols and configuration
- Central runtime struct: `test_data` (mgmt handles, expected settings, hciemu instance, condition counters).
- Scenario descriptor: `generic_data` (send opcode/params, expected status/payload, alt events, HCI expectations, setup behaviors).
- Key orchestration:
  - Setup: `test_pre_setup()`, `read_*_callback()`, `index_added_callback()`.
  - Test execution: `test_command_generic()`.
  - Validation hooks: `command_generic_callback()`, `command_generic_event_alt()`, `command_hci_callback()`, `command_hci_list_callback()`.
- Registered test cases include mesh feature enable/read/send/send-cancel and invalid length checks.

## Dependencies
- BlueZ shared test/mgmt infrastructure: `src/shared/tester.h`, `mgmt.h`, `queue.h`.
- Emulation stack: `emulator/hciemu.h`, `bthost.h`, `vhci.h`.
- Bluetooth mgmt/HCI headers and constants.

## Integration role
Acts as low-level conformance/regression verification for mesh mgmt opcodes and event semantics in controller-facing paths.

## Risks and notable issues
- Highly asynchronous; correctness depends on registering/unregistering event hooks and condition counters in exact order.
- Large `generic_data` matrix increases maintenance burden and accidental misconfiguration risk.
- Timing assumptions in emulation-driven tests can surface flaky behavior under heavy load.

## Study notes
- Start with `test_command_generic()` to understand the generic test engine.
- Then inspect concrete static vectors (`enable_mesh_*`, `mesh_send_*`) to map protocol expectations.
- Condition accounting (`unmet_conditions`) is the key pass/fail mechanism.
