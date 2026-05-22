# File Research: sources/base-system/bluez/doc/org.bluez.NetworkServer.rst

## Purpose
Specifies `org.bluez.NetworkServer1` for registering local PAN/BNEP server roles and bridge association.

## Important Symbols / Config
- Methods: `Register(uuid, bridge)`, `Unregister(uuid)`.
- Supported role UUIDs/aliases: `panu`, `nap`, `gn`.
- Registering enables SDP record publication and incoming BNEP service readiness.

## Dependencies
- Requires bridge interface existence and BlueZ PAN server backend.
- Interacts with SDP service advertisement.

## Integration Role
Used by network service components to expose host-side Bluetooth network access roles.

## Risks
- Incorrect bridge name silently breaks expected connectivity despite successful registration.
- Unregister/termination semantics can drop services unexpectedly on daemonized helpers.

## Study Notes
- Registration is per UUID role; multi-role service must register each explicitly.
