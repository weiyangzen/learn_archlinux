# Research: sources/base-system/bluez/doc/org.bluez.Battery.rst

## Purpose
Defines `org.bluez.Battery1` device battery reporting interface.

## Important symbols/config
- Properties: `Percentage` (byte), optional `Source` string.
- Object path anchored at device object.

## Dependencies and relations
- Can be fed by internal profile data or external `BatteryProvider` sources.

## Integration role
Unified battery telemetry surface for Bluetooth devices.

## Risks and edge cases
- `Source` is informational only; do not use as hard compatibility signal.

## Study notes
- Treat missing battery interface/properties as normal for many devices.
