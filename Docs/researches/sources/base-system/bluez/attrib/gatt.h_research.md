# Research: sources/base-system/bluez/attrib/gatt.h

## Purpose
Declares high-level asynchronous GATT client operations and related data structures for discovered services, characteristics, included services, and descriptors.

## Important symbols/config
- Characteristic property flags: `GATT_CHR_PROP_*`.
- CCC bits: `GATT_CLIENT_CHARAC_CFG_NOTIF_BIT`, `...IND_BIT`.
- Callback type: `gatt_cb_t(status, GSList*, user_data)`.
- Discovery/read/write structs:
  - `gatt_primary`, `gatt_included`, `gatt_char`, `gatt_desc`.
- Public operations:
  - service/char/desc discovery: `gatt_discover_primary`, `gatt_find_included`, `gatt_discover_char`, `gatt_discover_desc`
  - data operations: `gatt_read_char`, `gatt_write_char`, `gatt_write_cmd`, `gatt_signed_write_cmd`
  - long/reliable write primitives: `gatt_reliable_write_char`, `gatt_execute_write`
  - other: `gatt_read_char_by_uuid`, `gatt_exchange_mtu`, `gatt_parse_record`.

## Dependencies
- Depends on `GAttrib` async transport wrapper, BlueZ UUID/SDP types, and ATT range struct.

## Integration role
Provides user-facing GATT API contract for both CLI/non-interactive (`gatttool.c`) and interactive shell (`interactive.c`).

## Risks
- Asynchronous API requires caller-managed lifetime and callback ownership discipline.
- Mixed UUID16/UUID128 flows require careful type handling in implementations.

## Study notes
This header is the conceptual “API map” of legacy BlueZ GATT client behavior.
