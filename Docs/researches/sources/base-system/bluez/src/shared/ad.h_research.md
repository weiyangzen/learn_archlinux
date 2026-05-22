# Research: `sources/base-system/bluez/src/shared/ad.h`

## Purpose
Public interface and constants for BlueZ shared Advertisement Data helper (`bt_ad`). Defines AD type IDs, payload limits, data holder structs, and API for construction, mutation, serialization, and pattern matching.

## Important Symbols / Configuration
- Size limits: `BT_AD_MAX_DATA_LEN` (31), `BT_EA_MAX_DATA_LEN` (251), `BT_PA_MAX_DATA_LEN` (252).
- AD type constants: flags, service UUID/data types, appearance, manufacturer data, etc.
- `struct bt_ad_manufacturer_data`, `struct bt_ad_service_data`, `struct bt_ad_data`, `struct bt_ad_pattern`.
- Main API families:
  - lifecycle: `bt_ad_new`, `bt_ad_new_with_data`, `bt_ad_ref`, `bt_ad_unref`
  - capacity/serialization: `bt_ad_set_max_len`, `bt_ad_length`, `bt_ad_generate`, `bt_ad_is_empty`
  - field manipulation for UUID/manufacturer/service/name/appearance/flags/raw data
  - pattern support: `bt_ad_pattern_new`, `bt_ad_pattern_match`

## Dependencies
- `bluetooth/bluetooth.h` and `bluetooth/uuid.h` for UUID types.
- BlueZ queue abstraction (`struct queue` forward declaration) used in pattern matching API.

## Integration Role
- Shared contract for multiple BlueZ components that emit/consume advertising data.
- Keeps AD format handling centralized instead of duplicated in advertising, client, emulator, and monitor code.

## Risks / Observations
- Header exposes mutable pointers for internal payload buffers; caller ownership semantics must be respected carefully.
- Reserved AD types are only guarded in implementation (`ad.c`), not by type-safe enums.

## Study Notes
- API is intentionally C-minimal and queue-based; callers can iterate through manufacturer/service/custom elements via foreach callbacks.
- Pattern type uses fixed `BT_AD_MAX_DATA_LEN` storage to keep matcher allocation simple.
