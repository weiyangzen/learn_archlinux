# Research: sources/base-system/bluez/src/settings.c

## Purpose
Loads and stores GATT database attributes to/from INI-like key files (`GKeyFile`) for persistence.

## Important symbols/config
- Attribute type tags: `2800`/`2801`/`2802`/`2803` constants for service/include/characteristic.
- Loader path: `btd_settings_gatt_db_load` -> `gatt_db_load` -> `load_service/load_incl/load_chrc/load_desc`.
- Saver path: `btd_settings_gatt_db_store` -> `store_service/store_incl/store_chrc/store_desc`.
- Special handling: DB Hash characteristic (`GATT_CHARAC_DB_HASH`) value serialization.

## Dependencies
- GLib key-file and filesystem helpers.
- Shared ATT/GATT DB APIs.
- Bluetooth UUID conversion helpers (`bt_string_to_uuid`, `bt_uuid_to_string`).

## Integration role
Persistence layer between runtime GATT DB and on-disk state files.

## Risks
- Parsing is strict; malformed key entries can wipe runtime DB via `gatt_db_clear` on error.
- Partial schema drift between versions can break backward compatibility unless migration is handled upstream.

## Study notes
- Load order matters: services are loaded first, then includes/chars/descriptors.
- Store path replaces whole `Attributes` group each write to prevent stale entries.
