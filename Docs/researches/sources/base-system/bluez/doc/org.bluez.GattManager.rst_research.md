# Research: sources/base-system/bluez/doc/org.bluez.GattManager.rst

## Purpose
Documents `org.bluez.GattManager1` used by external apps to register local GATT services and client profiles.

## Important symbols/config
- Methods: `RegisterApplication(application, options)`, `UnregisterApplication(application)`.
- Requires application root implementing `org.freedesktop.DBus.ObjectManager`.
- Registered objects must implement appropriate GATT interfaces and D-Bus Properties.
- `InterfacesRemoved` from service subtree causes immediate service unregister.

## Dependencies and relations
- Integrates with `GattService1`, `GattCharacteristic1`, `GattDescriptor1`, `GattProfile1`.
- Used by `bluetoothctl-gatt` and custom GATT servers/clients.

## Integration role
Primary extension point for third-party GATT database/profile integration into BlueZ.

## Risks and edge cases
- Dynamic mutation/removal of registered service objects is not tolerated.
- Bus disconnect auto-unregisters all application services.

## Study notes
- Build stable object hierarchies before registration; avoid runtime structural churn.
