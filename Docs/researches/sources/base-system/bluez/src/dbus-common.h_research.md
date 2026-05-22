# Research: sources/base-system/bluez/src/dbus-common.h

## Purpose
Declarations for shared D-Bus helper functions used across daemon modules.

## Important symbols/config
- Dict append APIs (`dict_append_entry`, `dict_append_array`).
- Global connection accessors (`set_dbus_connection`, `btd_get_dbus_connection`).
- Icon mapping utilities (`class_to_icon`, `gap_appearance_to_icon`).

## Dependencies
- Requires DBus types in including translation units.

## Integration role
- Common include imported by many source files for D-Bus marshalling and shared connection retrieval.

## Risks
- Header intentionally thin; misuse risk is mostly around global connection lifetime and nullability of icon results.

## Study notes
- Keep this header stable; churn creates broad rebuild/refactor impact.
