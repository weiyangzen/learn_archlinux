# Research: sources/base-system/bluez/src/shared/gmap.h

## Purpose
Declares GMAP role/feature bit definitions and API for creating/attaching/finding GMAP objects and reading/updating role/feature state.

## Important symbols/config
- Role bits: `BT_GMAP_ROLE_*`, `BT_GMAP_ROLE_MASK`.
- Feature bit groups with shifts/masks for UGG/UGT/BGS/BGR.
- String macros for roles/features (`*_STR`) and list macros (`BT_GMAP_ROLE_LIST`, `BT_GMAP_FEATURE_LIST`).
- APIs: `bt_gmap_attach`, `bt_gmap_add_db`, `bt_gmap_find`, getters/setters, debug setup.

## Dependencies
- Expects `BIT()` macro availability from wider BlueZ headers.
- Ties to `bt_gatt_client` and `gatt_db` types.

## Integration role
Profile header consumed by code that needs symbolic GMAP capability management without hardcoding bit arithmetic.

## Risks / usage pitfalls
- Feature masks are segmented across byte lanes; callers must avoid mixing raw unmasked values.
- Setters operate only for local DB-backed instances (not client-attached), per implementation.

## Study notes
- Use with `gmap.c` to map symbolic bits to concrete GMAS characteristic values.
