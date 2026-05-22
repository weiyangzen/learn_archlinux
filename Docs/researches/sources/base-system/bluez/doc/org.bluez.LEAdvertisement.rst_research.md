# Research: sources/base-system/bluez/doc/org.bluez.LEAdvertisement.rst

## Purpose
Defines advertisement object schema `org.bluez.LEAdvertisement1` used by clients to describe LE advertising and scan-response payloads.

## Important symbols/config
- Lifecycle method: `Release()`.
- Required property: `Type` (`broadcast` or `peripheral`).
- Payload properties: `ServiceUUIDs`, `ManufacturerData`, `SolicitUUIDs`, `ServiceData`, generic `Data`.
- Experimental scan-response counterparts (`ScanResponse*`).
- Behavior/config properties: `Discoverable`, `DiscoverableTimeout`, `Includes`, `LocalName`, `Appearance`, `Duration`, `Timeout`, `SecondaryChannel`, `MinInterval`, `MaxInterval`, `TxPower`.
- Constraints: mutually exclusive field usage rules and interval validation.

## Dependencies and relations
- Registered through `LEAdvertisingManager1`.
- Daemon materializes structured fields into controller-specific AD/scan-response packets.

## Integration role
Declarative advertisement contract for app-defined BLE visibility/presence.

## Risks and edge cases
- Length constraints and conflicting fields can reject registration.
- `Type=broadcast` forbids discoverable properties.
- Some properties require manager feature support (e.g., per-instance tx power).

## Study notes
- Generate payload with strict budget accounting before registration attempts.
