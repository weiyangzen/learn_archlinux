# uhid.h Research

## Purpose
Public API for UHID abstraction used by BlueZ HID-related components.

## Important Symbols and Config
- Device class enum values (`BT_UHID_KEYBOARD`, `MOUSE`, `GAMING`, `TABLET`).
- Helper `bt_uhid_icon_to_type()` maps icon names to class enum.
- Constructors: `bt_uhid_new_default()`, `bt_uhid_new(fd)`.
- Ref/lifecycle APIs and close-on-unref toggle.
- Event callback registration and send/create/input/reply/destroy/replay operations.

## Dependencies
- Linux `uhid_event`, Bluetooth address types (`bdaddr_t`).

## Integration Role
Defines contract for profile layers to interact with UHID without direct kernel ioctl/read/write handling.

## Risks and Edge Cases
- Header inline icon mapping assumes exact icon strings.
- Return values combine boolean and errno-style integer APIs; caller must distinguish usage.

## Study Notes
- API surface intentionally supports both real `/dev/uhid` and injected fd for tests.
