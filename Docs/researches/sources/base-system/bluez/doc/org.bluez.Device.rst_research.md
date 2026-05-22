# Research: sources/base-system/bluez/doc/org.bluez.Device.rst

## Purpose
Defines `org.bluez.Device1`, the core remote-device object API for connectivity, pairing, profile control, and runtime metadata.

## Important symbols/config
- Methods: `Connect`, `Disconnect`, `ConnectProfile`, `DisconnectProfile`, `Pair`, `CancelPairing`, experimental `GetServiceRecords`.
- Signal: `Disconnected(reason, message)`.
- High-value properties: identity/addressing (`Address`, `AddressType`), trust/policy (`Trusted`, `Blocked`, `WakeAllowed`), connection state (`Connected`, `ServicesResolved`), security (`Paired`, `Bonded`, `LegacyPairing`, `CablePairing`), radio/AD data (`RSSI`, `TxPower`, `ManufacturerData`, `ServiceData`, `AdvertisingData`), set membership (`Sets`), optional `PreferredBearer`.
- Dual-mode connect policy prioritization and bearer preference are explicitly defined.

## Dependencies and relations
- Children include GATT service/characteristic/descriptor trees and other profile interfaces.
- Pairing depends on `Agent1`/`AgentManager1` availability.
- Interacts with `DeviceSet1` and bearer-specific interfaces.

## Integration role
Primary object apps use for almost all remote Bluetooth device interactions.

## Risks and edge cases
- Optional properties vary widely by transport, pairing state, and controller capability.
- Disconnect behavior differs for non-trusted LE devices (incoming blocked until reconnect intent).
- Bearer preference changes apply only while disconnected.
- Service record access is experimental/compatibility-focused and not general-purpose API.

## Study notes
- Build robust logic around `PropertiesChanged` rather than assuming static fields.
- Separate identity handling (`AddressType`, privacy) from display naming (`Alias`).
