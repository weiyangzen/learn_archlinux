# Research: sources/base-system/bluez/client/scripts/scan-le.bt

## Purpose
Powers on Bluetooth and starts LE scanning.

## Important symbols/config
- `power on`
- `scan le`

## Dependencies
- LE-capable controller and BlueZ scan support.

## Integration role
Minimal LE discovery bootstrap used as the LE counterpart to `scan-bredr.bt`.

## Risks
- No bounded scan duration or explicit stop command.

## Study notes
Useful for quick environment checks before running more complex LE Audio workflows.
