# Research: sources/base-system/bluez/client/scripts/scan-on.bt

## Purpose
Simple helper to power on and enable scanning.

## Important symbols/config
- `power on`
- `scan on`

## Dependencies
- BlueZ controller/scan support.

## Integration role
Generic scan bootstrap script for discovery-dependent workflows.

## Risks
- Scan mode is implicit (depends on BlueZ defaults/current settings).
- No stop or cleanup step.

## Study notes
This is the shortest generic discovery entrypoint in the set.
