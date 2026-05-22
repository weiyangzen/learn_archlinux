# Research: sources/base-system/bluez/doc/org.bluez.GattProfile.rst

## Purpose
Defines `org.bluez.GattProfile1` local profile object for client-side auto-connect profile declaration.

## Important symbols/config
- Method: `Release()` cleanup callback.
- Property: `UUIDs` list of service UUIDs for auto-connect.

## Dependencies and relations
- Registered through `GattManager1` application registration.

## Integration role
Signals profile interest so bluetoothd can proactively connect matching remote services.

## Risks and edge cases
- Over-broad UUID lists can create unnecessary auto-connect traffic.

## Study notes
- Scope UUIDs narrowly to real application requirements.
