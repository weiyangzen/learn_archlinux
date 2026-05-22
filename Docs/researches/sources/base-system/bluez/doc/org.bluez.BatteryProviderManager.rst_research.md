# Research: sources/base-system/bluez/doc/org.bluez.BatteryProviderManager.rst

## Purpose
Documents manager API (`org.bluez.BatteryProviderManager1`) for external battery provider registration.

## Important symbols/config
- Methods: `RegisterBatteryProvider(provider)`, `UnregisterBatteryProvider(provider)`.
- Registration root identifies subtree of `BatteryProvider1` objects.

## Dependencies and relations
- Mirrors provider objects into device-visible `Battery1` interface.

## Integration role
Bridge for third-party battery telemetry into BlueZ object model.

## Risks and edge cases
- Unregistering stops monitoring immediately; stale provider objects are ignored.

## Study notes
- Ensure explicit unregister on shutdown to avoid ambiguity during service restarts.
