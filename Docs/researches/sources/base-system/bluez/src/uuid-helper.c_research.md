# Research: sources/base-system/bluez/src/uuid-helper.c

## Purpose
Provides helper conversions between UUIDs, friendly service names, textual forms, and modalias strings.

## Important symbols/config
- `bt_modalias`: maps source/vendor/product/version to modalias (`bluetooth:` or `usb:` patterns).
- `bt_uuid2string`: normalizes UUID16/32/128 to canonical UUID128 string.
- Name/class table `bt_services[]`: maps short names (`hfp`, `spp`, `pbap-pce`, etc.) to service class IDs.
- `bt_name2string`: accepts friendly name, hex, or UUID128 and returns canonical string.
- `bt_string2uuid`: parses UUID128 string or maps service names/UUID16.

## Dependencies
- BlueZ SDP UUID conversion primitives and network byte-order helpers.

## Integration role
Shared utility used by profile registration, record matching, and config parsing paths.

## Risks
- Mapping table is static; missing aliases lead to parse failures for newer profiles unless updated.
- `is_uuid128` is format-shape validation only; semantic UUID validation is minimal.

## Study notes
- Many call sites rely on tolerant input forms (friendly names, short hex).
