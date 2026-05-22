# Research: sources/base-system/bluez/doc/org.bluez.AdminPolicySet.rst

## Purpose
Defines admin policy write API (`org.bluez.AdminPolicySet1`) for persistent, system-wide bluetoothd policy.

## Important symbols/config
- Method: `SetServiceAllowList(array{string} UUIDs)`.
- Semantics: blocks incoming/outgoing connections for services not in allowlist.
- Empty list means allow all services.
- Marked experimental.

## Dependencies and relations
- Status/visibility exposed via `org.bluez.AdminPolicyStatus1`.
- Tooling: `bluetoothctl-admin`.

## Integration role
Provides centralized policy gate that applies across all clients and survives daemon restart.

## Risks and edge cases
- Misconfigured allowlist can globally break profile connectivity.
- Overwrites are absolute (last call wins).

## Study notes
- Keep allowlist changes audited with rollback values.
