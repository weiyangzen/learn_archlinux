# Research: sources/base-system/bluez/src/dbus-common.c

## Purpose
Small shared D-Bus utility layer: dictionary append wrappers, global bus connection storage, and icon mapping helpers from class/appearance values.

## Important symbols/config
- Connection singleton functions: `set_dbus_connection`, `btd_get_dbus_connection`.
- Dict wrappers: `dict_append_entry`, `dict_append_array`.
- Classification helpers: `class_to_icon(uint32_t class)`, `gap_appearance_to_icon(uint16_t appearance)`.

## Dependencies
- GLib/DBus and `gdbus` dict helper functions.

## Integration role
- Used broadly by modules that need shared DBus connection access or standardized icon derivation for UI-facing properties.

## Risks
- Global connection pointer assumes initialization ordering correctness.
- Icon mappings are heuristic; unmapped classes return `NULL` and callers must handle that.

## Study notes
- Verify all icon consumers handle `NULL`/`unknown` safely in D-Bus property generation.
