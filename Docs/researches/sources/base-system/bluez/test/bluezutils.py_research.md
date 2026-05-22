# Research: sources/base-system/bluez/test/bluezutils.py

## Purpose
Shared helper module that locates BlueZ adapter/device objects from ObjectManager data.

## Important Symbols / Config
- Constants: `SERVICE_NAME`, `ADAPTER_INTERFACE`, `DEVICE_INTERFACE`.
- `get_managed_objects()`: one-shot snapshot via `org.freedesktop.DBus.ObjectManager`.
- `find_adapter[_in_objects]()` and `find_device[_in_objects]()` with optional adapter scoping.

## Dependencies
- `dbus.SystemBus()` and BlueZ object model layout.

## Integration Role
- Central utility imported by many scripts (`simple-agent`, `test-*`, media tests).
- Normalizes adapter/device lookup logic and reduces script duplication.

## Risks / Caveats
- Raises generic `Exception` strings on lookup failure (coarse error handling).
- Re-creates `SystemBus()` per call path; acceptable for tests, not optimized.

## Study Notes
Useful baseline for how BlueZ object paths correlate to adapter and device address filtering.
