# Research: sources/base-system/bluez/tools/hciattach_ti.c

## Purpose
Texas Instruments BRF/TI connectivity backend that executes `.bts` action scripts to configure firmware, serial parameters, optional deep-sleep command sequencing, and post-attach continuation over HCI socket.

## Important Symbols / Config
- BTS format structures: `bts_header`, `bts_action`, action-specific payload structs.
- Script loading/execution:
- `bts_load_script()`, `bts_fetch_action()`, `brf_do_action()`, `brf_do_script()`.
- Action types handled: send command, wait event (noop marker), serial change, delay, remarks.
- `brf_action_is_deep_sleep()` detects TI deep sleep opcode (`0xFD0C`) to split pre/post phases.
- Device identification:
- `is_it_texas()` checks manufacturer ID.
- `get_firmware_name()` derives file `TIInit_<chip>.<maj>.<min>.bts`.
- Entrypoints:
- `texas_init()` runs first script phase on UART.
- `texas_post()` opens HCI device and runs remaining actions through socket requests.

## Dependencies
- Shared attach helpers, BlueZ `hci_send_req`, and firmware files under `/lib/firmware/ti-connectivity/`.

## Integration Role
- Main TI backend used by `hciattach` `texas` profile with two-phase initialization.

## Risks
- Script interpreter assumes valid BTS binary layout and trusted action data.
- `ACTION_WAIT_EVENT` path is effectively placeholder (no explicit event wait logic), relying on surrounding flow.
- Timing-sensitive interactions (delays, HCILL boundary) may vary by platform.

## Study Notes
- Script execution is intentionally split before/after deep-sleep config to accommodate transport/protocol transition.
