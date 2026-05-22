# uinput.h Research

## Purpose
Declares uinput helper object and key-map contract used by BlueZ input-emulation code.

## Important Symbols and Config
- `struct bt_uinput_key_map { name, code, uinput }` maps logical key names/codes to Linux uinput key constants.
- Constructor/config APIs: `bt_uinput_new`, `bt_uinput_set_debug`, `bt_uinput_create`, `bt_uinput_destroy`.
- Event API: `bt_uinput_send_key()`.

## Dependencies
- Bluetooth and Linux input type forward declarations (from included headers in users).

## Integration Role
Header-level boundary for modules that translate Bluetooth control signals into Linux input device behavior.

## Risks and Edge Cases
- Caller is responsible for providing valid sentinel-terminated key map (`name == NULL` terminates loop in implementation).

## Study Notes
- API is minimal by design and focused on key events rather than full HID emulation.
