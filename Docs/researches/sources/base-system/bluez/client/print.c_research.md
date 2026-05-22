# Research: sources/base-system/bluez/client/print.c

## Purpose
Shared formatting/inspection helpers for BlueZ client D-Bus properties and iterators. Centralizes readable output for primitive, variant, array, dict-entry, and UUID values.

## Important symbols and configuration
- Core functions:
  - `print_iter(label, name, DBusMessageIter *iter)` recursive value renderer.
  - `print_property_with_label(proxy, name, label)` and `print_property(proxy, name)` wrappers around `g_dbus_proxy_get_property`.
  - `print_uuid(label, name, uuid)` with UUID-to-name mapping/truncation formatting.
- Helper:
  - `print_fixed_iter(...)` prints fixed-array payloads through `bt_shell_hexdump`.
- Special behavior:
  - For property name `UUID` string values, auto-routes to `print_uuid`.
  - Dict entries with string keys are flattened as `name.key` labels.

## Dependencies
- `gdbus/gdbus.h` D-Bus iterator/proxy API.
- `src/shared/shell.h` for shell printing/hexdump.
- `src/shared/util.h` for `bt_uuidstr_to_str`.

## Integration role
- Used across client modules (`player.c`, `telephony.c`, likely others) to keep output behavior consistent and reduce duplicate D-Bus decoding logic.
- Supports debugging and CLI UX for property change callbacks and `show` commands.

## Risks and edge cases
- Output-only module, but recursive iterator traversal can be noisy for large nested payloads.
- Type handling is intentionally selective; unsupported types degrade to generic "unsupported type" message.
- Hexdump paths for fixed arrays expose raw binary, useful for debug but not semantic decoding.

## Study notes
- Good first stop for understanding how all bluetoothctl client modules present D-Bus values.
- If adding new D-Bus property types in other modules, extend here for consistent display.
