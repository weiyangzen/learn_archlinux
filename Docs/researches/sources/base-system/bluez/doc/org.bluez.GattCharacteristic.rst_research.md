# Research: sources/base-system/bluez/doc/org.bluez.GattCharacteristic.rst

## Purpose
Specifies `org.bluez.GattCharacteristic1` for both remote-client and local-server characteristic attributes.

## Important symbols/config
- Methods: `ReadValue`, `WriteValue`, optional `AcquireWrite`, `AcquireNotify`, `StartNotify`, `StopNotify`, optional server `Confirm`.
- Options include `offset`, `mtu`, `device`, `link`, write `type`, `prepare-authorize`.
- Properties: `UUID`, `Service`, cached `Value`, `Flags`, `Notifying`, optional acquisition flags, `Handle` (client/server semantics differ), `MTU`.
- File-descriptor acquire flows lock traditional method paths and require close/HUP handling.

## Dependencies and relations
- Belongs to `GattService1`; descriptors under `GattDescriptor1`.
- Registered/managed via `GattManager1` application hierarchy.

## Integration role
Core data-plane API for GATT value access, notifications, and server characteristic publication.

## Risks and edge cases
- Method availability depends on flags and role (client vs server).
- MTU renegotiation can delay acquire calls and close FDs on reconnect.
- Concurrent notify/acquire sessions have explicit locking constraints.

## Study notes
- Implement strict capability checks (`Flags`, optional properties) before choosing read/write/acquire strategy.
