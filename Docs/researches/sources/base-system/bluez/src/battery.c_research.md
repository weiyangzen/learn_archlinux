# Research: sources/base-system/bluez/src/battery.c

## Purpose
Implements local `org.bluez.Battery1` objects and `org.bluez.BatteryProviderManager1` registration flow for external battery providers (`org.bluez.BatteryProvider1`). Handles provider lifecycle and property-change propagation.

## Important symbols/config
- Interfaces: `Battery1`, `BatteryProvider1`, `BatteryProviderManager1`.
- Core types: `btd_battery`, `btd_battery_provider_manager`, `battery_provider`.
- Public APIs: `btd_battery_register/unregister/update`, provider manager create/destroy.
- Data smoothing/filtering: `bt_battery_charge()` filter in `btd_battery_update`.
- Provider callbacks: proxy add/remove and `Percentage` change watch update mapped to exported device path battery object.

## Dependencies
- Adapter/device lookup APIs, `gdbus` client/proxy helpers, shared queue/util, `src/shared/battery.h` filter utilities.

## Integration role
- Bridges provider-published battery state into canonical BlueZ per-device `Battery1` property model.
- Cleans up provider-owned batteries automatically on provider disconnect/unregister.

## Risks
- Global static `batteries` list with shared ownership across providers requires strict path uniqueness and teardown discipline.
- Provider path-to-device assumptions can silently skip data for temporary/nonexistent devices.
- `battery_free` manually calls both `bt_battery_free` and `free` on filter pointer; correctness depends on allocator contract of shared battery API.

## Study notes
- Validate provider race behavior: provider removed while property update callbacks are in flight.
