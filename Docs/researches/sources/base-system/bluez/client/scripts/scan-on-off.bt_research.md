# Research: sources/base-system/bluez/client/scripts/scan-on-off.bt

## Purpose
Toggles scanning on, prints controller state, turns scanning off, then exits.

## Important symbols/config
- `scan on`
- `show`
- `scan off`
- `quit`

## Dependencies
- BlueZ generic scan control (mode inherited from current adapter config/defaults).

## Integration role
State-transition smoke test for scan control lifecycle and immediate introspection via `show`.

## Risks
- Does not include `power on`; assumes controller is already powered or auto-powered externally.
- `show` may not expose detailed scan metrics, only adapter properties.

## Study notes
More test-oriented than `scan-on.bt` because it includes both disable and process exit.
