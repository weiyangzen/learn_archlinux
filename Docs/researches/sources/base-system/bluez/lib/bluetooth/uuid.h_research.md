# Research: sources/base-system/bluez/lib/bluetooth/uuid.h

## Purpose
Declares Bluetooth UUID constants (profiles/services/characteristics) and generic UUID manipulation API (`bt_uuid_t` + utility functions).

## Important Symbols and Config
- Extensive string and numeric UUID macros for classic profiles, GATT services/chars/descriptors, LE Audio, mesh, telephony/media/gaming/call control domains.
- Core type: `bt_uuid_t` with tagged union (`BT_UUID16/32/128`).
- API declarations: constructors, comparisons, normalization (`bt_uuid_to_uuid128`), string parse/format, LE encoding.
- Helper: `bt_uuid_len` inline to return byte length from type.

## Dependencies
- Requires `uint128_t` type from BlueZ base headers included by consumers.

## Integration Role
- Central UUID vocabulary and utility contract for BlueZ modules and tools.
- Enables consistent symbolic naming of SIG-assigned and vendor/service UUIDs.

## Risks
- Macro sprawl and mixed string/numeric forms can cause inconsistent caller usage.
- Comments include TODO-era notes in some sections; consumers must verify spec finalization where noted.

## Study Notes
- Works as both registry-like constant catalog and functional API surface.
- Numeric characteristic/service IDs are often paired with string equivalents for interoperability paths.
