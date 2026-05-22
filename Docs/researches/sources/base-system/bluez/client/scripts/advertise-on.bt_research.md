# Research: sources/base-system/bluez/client/scripts/advertise-on.bt

## Purpose
Simple automation script that powers on Bluetooth and enables advertising with default settings.

## Important symbols/config
- `power on`
- `advertise on`

## Dependencies
- BlueZ `bluetoothctl`.
- Active local Bluetooth adapter.

## Integration role
Baseline helper for tests that need advertising enabled without selecting specific advertising subtype payloads.

## Risks
- Uses implicit defaults; behavior may differ if prior runtime config persists.
- No cleanup step (advertising remains enabled after execution).

## Study notes
Compared to specialized advertise scripts (`advertise broadcast`, `advertise peripheral`), this one is the generic entry path.
