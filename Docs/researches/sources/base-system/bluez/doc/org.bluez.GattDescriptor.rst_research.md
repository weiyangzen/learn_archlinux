# Research: sources/base-system/bluez/doc/org.bluez.GattDescriptor.rst

## Purpose
Defines `org.bluez.GattDescriptor1` for remote and local descriptor attributes.

## Important symbols/config
- Methods: `ReadValue(flags)`, `WriteValue(value, flags)`.
- Flags/options include `offset`, `mtu`, `device`, `link`, `prepare-authorize`.
- Properties: `UUID`, `Characteristic`, optional cached `Value`, `Flags`, `Handle` (client/server distinctions).

## Dependencies and relations
- Attached beneath `GattCharacteristic1` and service hierarchy managed by `GattManager1`.

## Integration role
Descriptor-level access control and metadata/data interaction in GATT trees.

## Risks and edge cases
- Role-dependent behavior (server vs client) can be misapplied.
- Security-related flags (`encrypt-*`, `secure-*`, `authorize`) demand policy-aware callers.

## Study notes
- Keep descriptor operations symmetric with characteristic security policy to avoid authorization mismatches.
