# Research: sources/base-system/bluez/client/scripts/power-on.bt

## Purpose
Turns Bluetooth power on, shows adapter status, and exits.

## Important symbols/config
- `power on`
- `show` (prints current controller properties)
- `quit`

## Dependencies
- BlueZ `bluetoothctl` with accessible default controller.

## Integration role
Minimal diagnostic startup script to ensure adapter is active and inspect current configuration quickly.

## Risks
- No retries; transient adapter startup delays can produce incomplete state visibility.

## Study notes
Commonly paired with other scripts as a quick preflight sanity check.
