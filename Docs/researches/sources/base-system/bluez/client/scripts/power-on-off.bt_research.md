# Research: sources/base-system/bluez/client/scripts/power-on-off.bt

## Purpose
Basic lifecycle script that powers the adapter on, powers it off, and exits the client.

## Important symbols/config
- `power on`
- `power off`
- `quit`

## Dependencies
- BlueZ controller power management through `bluetoothctl`.

## Integration role
Utility smoke script for validating power toggling and clean client termination.

## Risks
- No state checks between transitions.
- Can interfere with concurrent Bluetooth operations by powering controller down.

## Study notes
Useful for sanity checks and reproducible reset behavior between tests.
