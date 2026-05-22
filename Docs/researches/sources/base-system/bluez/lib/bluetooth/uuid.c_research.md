# Research: sources/base-system/bluez/lib/bluetooth/uuid.c

## Purpose
Implements generic Bluetooth UUID utilities for creation, comparison, string conversion/parsing, and little-endian export.

## Important Symbols and Config
- Base UUID constant and offsets: `bluetooth_base_uuid`, `BASE_UUID16_OFFSET`, `BASE_UUID32_OFFSET`.
- Conversion internals: `bt_uuid16_to_uuid128`, `bt_uuid32_to_uuid128`, `bt_uuid_to_uuid128`.
- Constructors/comparators: `bt_uuid16_create`, `bt_uuid32_create`, `bt_uuid128_create`, `bt_uuid_cmp`, `bt_uuid16_cmp`, `bt_uuid_strcmp`.
- String APIs: `bt_uuid_to_string`, `bt_string_to_uuid` with helpers detecting 16/32/128/base forms.
- Wire export: `bt_uuid_to_le` (16 LE direct, 32 promoted to 128, 128 byte-swapped).

## Dependencies
- Uses BlueZ endian/byte-swap helpers from `bluetooth/bluetooth.h` and local declarations from `uuid.h`.

## Integration Role
- Shared utility layer used across BlueZ components where normalized UUID handling is needed.
- Supports tolerant parsing of canonical and short-form UUID strings.

## Risks
- String form validation is length/pattern-based; edge-case invalid inputs still depend on `strto*` behavior.
- Endianness conversions are subtle; incorrect future edits can silently break matching/interoperability.

## Study Notes
- Clear distinction: host-order short UUIDs vs big-endian canonical 128-bit storage.
- `bt_uuid_cmp` normalizes to 128-bit before compare, simplifying mixed-width equality checks.
