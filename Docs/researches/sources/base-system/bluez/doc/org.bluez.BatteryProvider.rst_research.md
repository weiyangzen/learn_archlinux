# Research: sources/base-system/bluez/doc/org.bluez.BatteryProvider.rst

## Purpose
Defines application-provided battery objects via `org.bluez.BatteryProvider1`.

## Important symbols/config
- Must expose same battery properties as `Battery1` plus mandatory `Device` object path.
- Provider object paths are under registered provider root.

## Dependencies and relations
- Lifecycle controlled by `BatteryProviderManager1` registration.

## Integration role
Extends battery reporting for profiles/devices where bluetoothd lacks direct battery extraction.

## Risks and edge cases
- Incorrect device path mapping can attach battery data to wrong device.

## Study notes
- Keep provider object model stable and synchronized with device lifetime.
