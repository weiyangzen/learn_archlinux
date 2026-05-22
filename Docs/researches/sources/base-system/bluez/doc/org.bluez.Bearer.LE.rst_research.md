# Research: sources/base-system/bluez/doc/org.bluez.Bearer.LE.rst

## Purpose
Defines experimental LE-bearer specific control interface `org.bluez.Bearer.LE1`.

## Important symbols/config
- Methods: `Connect()`, `Disconnect()`.
- Signal: `Disconnected(reason, message)`.
- Properties mirror BR/EDR bearer API: `Adapter`, `Paired`, `Bonded`, `Connected`.

## Dependencies and relations
- Works alongside `Device1` connect logic for dual-bearer devices.

## Integration role
Explicit LE bearer management for clients needing transport-specific policies.

## Risks and edge cases
- Same disconnect caveats as BREDR; ACL-LE termination may be forceful.
- Experimental stability/availability depends on daemon build and version.

## Study notes
- Prefer feature-detection and fallback to `Device1` when unavailable.
