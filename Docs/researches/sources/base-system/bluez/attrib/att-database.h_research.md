# Research: sources/base-system/bluez/attrib/att-database.h

## Purpose
Defines the in-memory attribute record shape and simple access-control requirement flags used by legacy BlueZ ATT/GATT database code.

## Important symbols/config
- `enum { ATT_NONE, ATT_AUTHENTICATION, ATT_AUTHORIZATION, ATT_NOT_PERMITTED }`: coarse read/write policy markers.
- `struct attribute`:
  - identity: `handle`, `uuid`
  - access policy: `read_req`, `write_req`
  - behavior hooks: `read_cb`, `write_cb`, `cb_user_data`
  - storage: `len`, `data`

## Dependencies
- Uses `uint16_t`, `size_t`, `uint8_t`, GLib pointer types, and BlueZ `bt_uuid_t`/`btd_device` types from external headers.

## Integration role
Acts as a minimal contract for ATT database entries so higher layers can enforce permissions and invoke dynamic read/write callbacks per attribute.

## Risks
- Access requirements are coarse enums (no fine-grained permission matrix).
- Raw `data` pointer + callback model requires strict ownership/lifetime discipline from callers.

## Study notes
This header is intentionally small and declarative; behavior is implemented elsewhere in ATT/GATT handling layers.
