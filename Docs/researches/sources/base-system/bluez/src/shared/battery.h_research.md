# Research: `sources/base-system/bluez/src/shared/battery.h`

## Purpose
Declares the minimal battery filtering API and its fixed algorithm constants.

## Important Symbols and Config
- Constants:
  - `LAST_CHARGES_SIZE` = 8.
  - `MAX_CHARGE_STEP` = 5.
- Opaque type: `struct bt_battery`.
- Public functions:
  - `bt_battery_new()`.
  - `bt_battery_free()`.
  - `bt_battery_charge()`.

## Dependencies
- Only requires `<stdint.h>` for percentage type.

## Integration Role
- Provides a tiny shared interface for charge smoothing without exposing internal queue logic.

## Risks and Edge Cases
- Contract does not document ownership/free semantics beyond function names; implementation behavior should be reviewed by callers.
- Small fixed window/step thresholds may not suit all hardware sensors.

## Study Notes
- Header is intentionally compact; implementation details and edge behavior are in `battery.c`.
