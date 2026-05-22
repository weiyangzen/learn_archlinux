# Research: sources/base-system/bluez/doc/org.bluez.GattService.rst

## Purpose
Defines `org.bluez.GattService1` for both remote (client-view) and local (server-exported) GATT services.

## Important symbols/config
- Properties: `UUID`, `Primary`, optional `Device`, optional `Includes`, `Handle` (role-dependent mutability).
- Server-side optional writable `Handle` supports explicit allocation requests (`0x0000` for auto-allocate).

## Dependencies and relations
- Parent for characteristic/descriptor objects.
- Published via `GattManager1` object-manager hierarchy.

## Integration role
Top-level logical container for GATT attribute groups.

## Risks and edge cases
- Handle assignment conflicts can fail registration.
- `Device` presence differs by role (remote only).

## Study notes
- Keep service hierarchy and handle strategy deterministic before registration.
