# File Research: sources/base-system/bluez/doc/org.bluez.Network.rst

## Purpose
Documents `org.bluez.Network1` client-side PAN/BNEP connection management per remote device.

## Important Symbols / Config
- Methods: `Connect(uuid)`, `Disconnect()`.
- UUID aliases: `panu`, `nap`, `gn` (or full UUID strings).
- Properties: `Connected`, optional `Interface`, optional `UUID`.

## Dependencies
- Uses BlueZ network profile plumbing and kernel BNEP interfaces.
- Role mapping aligns with PAN profile UUIDs.

## Integration Role
Provides D-Bus entry point for bringing up/down Bluetooth network interfaces.

## Risks
- Client process exit auto-closes connection; long-running ownership assumptions can fail.
- Role mismatch (`uuid`) yields runtime errors.

## Study Notes
- Keep `Disconnect()` in error/timeout cleanup paths to avoid orphaned attempts.
