# Research: sources/base-system/bluez/client/scripts/gatt-batt.bt

## Purpose
Registers a minimal local GATT Battery Service application with one readable/notifiable Battery Level characteristic.

## Important symbols/config
- `gatt.register-service 0x180f` (Battery Service UUID16).
- Confirmation `yes`.
- `gatt.register-characteristic 0x2a19 read,notify` (Battery Level characteristic).
- Initial value: `64` (decimal, commonly interpreted as percentage).
- `gatt.register-application` finalizes publication.

## Dependencies
- BlueZ GATT server feature availability.
- Adapter state permitting local attribute database registration.

## Integration role
Acts as a concise example for GATT server-side registration flow and provides a test service for client read/notify behavior.

## Risks
- Static value and no update loop; notify usefulness is limited without external characteristic updates.
- No teardown/unregister path in script.

## Study notes
Good reference for UUID16-based quick GATT prototyping in `bluetoothctl` scripting mode.
