# Research: sources/base-system/bluez/src/settings.h

## Purpose
Declares public GATT DB persistence APIs.

## Important symbols/config
- `btd_settings_gatt_db_load(struct gatt_db *db, const char *filename)`
- `btd_settings_gatt_db_store(struct gatt_db *db, const char *filename)`

## Dependencies
- Depends on shared `gatt_db` type.

## Integration role
Header boundary for modules that persist/reload GATT attribute DBs.

## Risks
- Caller must coordinate load/store timing with live GATT operations to avoid state races.

## Study notes
- License is LGPL-2.1-or-later (different from many neighboring GPL files).
