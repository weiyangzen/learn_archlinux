# Research: sources/base-system/bluez/src/battery.h

## Purpose
Declares battery object and battery provider manager APIs for adapter-level integration.

## Important symbols/config
- `btd_battery_register/unregister/update`.
- `btd_battery_provider_manager_create/destroy`.
- Forward declarations for `btd_adapter`, `btd_battery`, and manager type.

## Dependencies
- Uses `uint8_t` percentage value semantics and adapter pointer for manager binding.

## Integration role
- Consumed by code that exports device battery status or manages provider registration per adapter.

## Risks
- API assumes caller keeps track of battery registration state before update/unregister.

## Study notes
- Review call sites to ensure unregister is always paired with register on all error paths.
