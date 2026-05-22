# Research: sources/base-system/bluez/client/scripts/advertise-peripheral.bt

## Purpose
Powers on the adapter and sets advertising type to peripheral mode.

## Important symbols/config
- `power on`
- `advertise peripheral`

## Dependencies
- BlueZ `bluetoothctl` command parser.
- LE-capable adapter for peripheral advertising semantics.

## Integration role
Companion micro-script to verify explicit peripheral advertising path, separate from generic `advertise on` and broadcast mode.

## Risks
- Lacks result checks and does not verify active LE role support.
- Existing adapter state can influence observed behavior.

## Study notes
Useful when isolating role-specific advertising behavior in regression checks.
