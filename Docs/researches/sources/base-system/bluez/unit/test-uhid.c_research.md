# Research: sources/base-system/bluez/unit/test-uhid.c

## Purpose
`test-uhid.c` validates BlueZ uHID wrapper behavior (`src/shared/uhid.h`) for command emission and event handling, including optional real device creation flow when permissions permit.

## Important Symbols and Config
- `struct test_pdu`, `struct test_device`, `struct test_data`, `struct context`: encode expected UHID frames, optional HID device metadata, and runtime channels.
- Macros:
- `event(...)`: expected frame descriptor.
- `define_test` / `define_test_device`: register generic and device-specific tests.
- Key control flow:
- `create_context`: either opens a real uhid endpoint (`bt_uhid_new_default`) for privileged device tests, or socketpair-backed fake transport (`bt_uhid_new`).
- `test_client`: emits create/destroy/feature/input commands.
- `test_server`: registers handlers and injects incoming events.
- `test_handler` and `send_pdu`: strict byte-for-byte verification of expected traffic.
- Built-in device fixture: `mx_anywhere_3` with full HID report descriptor.

## Dependencies
- BlueZ: `uhid`, shared `util` and `tester`.
- Linux uhid ABI (`struct uhid_event`), GLib main loop (`GIOChannel`, sources).

## Integration Role
- Regression guard for uHID glue layer between BlueZ HID profile logic and kernel/user-space event framing.
- Verifies both outbound command serialization and inbound event dispatch callbacks.

## Risks
- Root/permissions branch changes execution behavior for device tests; non-root environments rely on emulation path only.
- Assertions compare exact frame size and payload; protocol extensions or structure packing changes can invalidate cases.
- Minimal negative-path coverage (focuses mostly on expected-success and exact-message scenarios).

## Study Notes
- The socketpair harness pattern is reusable for other binary protocol tests.
- `bt_uhid_register`/`bt_uhid_send` usage is clear here and maps directly to event-type-specific callback validation.
