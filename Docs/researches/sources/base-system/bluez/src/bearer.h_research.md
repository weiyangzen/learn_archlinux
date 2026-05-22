# Research: sources/base-system/bluez/src/bearer.h

## Purpose
Header for experimental bearer interfaces and bearer lifecycle/event hooks.

## Important symbols/config
- Interface constants:
  - `org.bluez.Bearer.BREDR1`
  - `org.bluez.Bearer.LE1`
- APIs: `btd_bearer_new/destroy`, and state hooks `btd_bearer_paired/bonded/connected/disconnected`.

## Dependencies
- Depends on `btd_device` forward declaration and `uint8_t` bearer type/reason fields.

## Integration role
- Called by device connection state machinery to publish bearer-level D-Bus updates.

## Risks
- Header does not encode threading or call-order requirements; callers must follow implementation assumptions.

## Study notes
- Map where both bearer objects are created for dual-mode devices.
