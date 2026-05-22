# Research: sources/base-system/bluez/client/scripts/advertise-broadcast.bt

## Purpose
Minimal `bluetoothctl` script to power up the adapter and switch advertising mode to `broadcast`.

## Important symbols/config
- `power on`: enables controller operations.
- `advertise broadcast`: selects broadcast advertising profile/state.

## Dependencies
- BlueZ `bluetoothctl` client with script/command input support.
- A local HCI adapter (commonly `hci0`) managed by BlueZ.

## Integration role
Acts as a tiny smoke-test or setup helper in the script set for validating broadcast advertising command handling.

## Risks
- No validation/checkpoints; failures are silent unless caller watches stderr/logs.
- Assumes controller is present and not rfkill-blocked.

## Study notes
This file is intentionally terse and is best paired with `show`/state inspection scripts when debugging adapter state transitions.
