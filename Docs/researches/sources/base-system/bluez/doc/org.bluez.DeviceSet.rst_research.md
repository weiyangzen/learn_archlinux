# Research: sources/base-system/bluez/doc/org.bluez.DeviceSet.rst

## Purpose
Defines experimental grouped-device API `org.bluez.DeviceSet1` for coordinated connect/disconnect of set members.

## Important symbols/config
- Methods: `Connect()`, `Disconnect()` over member device list in sequence.
- Properties: `Adapter`, `AutoConnect`, `Devices`, `Size`.
- Object path keyed by `set_{sirk}`.

## Dependencies and relations
- Operates on underlying `Device1` semantics for each member.

## Integration role
Higher-level orchestration for coordinated multi-device sets.

## Risks and edge cases
- Sequential operations can partially succeed; caller must handle per-member fallout.
- Experimental API and set composition behavior may evolve.

## Study notes
- Treat set operations as orchestration, not atomic transactions.
