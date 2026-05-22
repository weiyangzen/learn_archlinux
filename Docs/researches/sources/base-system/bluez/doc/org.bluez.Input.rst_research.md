# Research: sources/base-system/bluez/doc/org.bluez.Input.rst

## Purpose
Documents `org.bluez.Input1` HID-related reconnect behavior metadata.

## Important symbols/config
- Property: `ReconnectMode` with enum `none|host|device|any` derived from HID profile SDP attributes.

## Dependencies and relations
- Exposed on device objects representing HID profile context.

## Integration role
Provides policy hint for reconnect ownership (host vs device).

## Risks and edge cases
- Mode is descriptive; real-world device behavior may still diverge.

## Study notes
- Use as UI/policy hint, not as strict reconnection guarantee.
