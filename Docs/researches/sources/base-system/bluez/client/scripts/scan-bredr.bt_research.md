# Research: sources/base-system/bluez/client/scripts/scan-bredr.bt

## Purpose
Enables Bluetooth power and starts BR/EDR discovery scan.

## Important symbols/config
- `power on`
- `scan bredr`

## Dependencies
- Controller support for BR/EDR scanning.
- BlueZ discovery state machine.

## Integration role
Legacy/classic Bluetooth discovery helper, complementary to LE scan scripts.

## Risks
- No explicit stop command; scanning may continue after script completion depending on caller behavior.
- Not suitable for LE-only adapters.

## Study notes
Useful to isolate classic discovery issues from LE discovery behaviors.
