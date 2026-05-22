# Research: sources/base-system/bluez/tools/gatt-service.c

## Purpose
D-Bus GATT server example registering three custom services/characteristics/descriptors and exposing read/write operations through BlueZ `GattManager1`.

## Important Symbols / Config
- Interfaces: `GATT_SERVICE_IFACE`, `GATT_CHR_IFACE`, `GATT_DESCRIPTOR_IFACE`, manager `org.bluez.GattManager1`.
- Data models:
- `struct characteristic` (uuid/path/value/props/service path)
- `struct descriptor` (uuid/path/value/props/parent chr)
- Property/method handlers:
- Characteristic: `ReadValue`, `WriteValue`, `StartNotify` (not supported), `StopNotify`.
- Descriptor: `ReadValue`, `WriteValue`.
- Service includes logic:
- `service_get_includes()` emits `/service3` and `/service2` for matching UUID prefixes.
- `service_exist_includes()` gates Includes visibility.
- Registration pipeline:
- `create_services_one/two/three()` -> `register_service()` + `register_characteristic()`.
- `register_app()` invokes BlueZ `RegisterApplication`.

## Dependencies
- GLib main loop and signalfd.
- BlueZ gdbus helpers and error interface helpers.

## Integration Role
- Developer reference implementation for external GATT application registration via D-Bus.

## Risks
- UUID constants include nonstandard/testing values; not production profile behavior.
- `chr_set_value()` parse check appears inverted (`if (!parse_value(...))`), likely causing invalid-argument handling bug.
- In-memory value storage has no bounds policy beyond message-provided length.

## Study Notes
- Demonstrates property-change emission (`g_dbus_emit_property_changed`) after writes.
- Uses explicit signal fd handling instead of default GLib signal helpers.
