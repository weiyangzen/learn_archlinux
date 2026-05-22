# Research: sources/base-system/bluez/doc/qualification/avctp-pics.rst

## Purpose
This file declares AVCTP ICS/PICS support for qualification, covering protocol version, dual roles (Controller/Target), and transport/control capability toggles.

## Important symbols/config
- Core symbol namespace: `TSPC_AVCTP_*`.
- Version selected: `AVCTP 1.4`.
- Roles selected: both `Controller` and `Target`.
- Controller/Target capability profile is largely symmetric:
- Mandatory transaction label, packet type, message type, PID/IPID handling selected.
- Event registration for reception/connect/disconnect selected.
- Connect/disconnect/send-message APIs selected.
- Message fragmentation not selected in either role.
- Multiple-channel establishment support not selected on controller side.

## Dependencies
- Foundation transport profile consumed by AVRCP and related AV control signaling.
- Interacts with AVCTP test evidence in `avctp-pts.rst`.

## Integration role
- Defines the low-level control transport behavior that higher-level AVRCP features rely on.
- Provides profile claim boundaries for what PTS should expect from CT and TG paths.

## Risks
- Fragmentation unselected can limit large-message interoperability scenarios.
- Symmetric role enablement increases surface area; missing TG test depth could leave gaps.

## Study notes
- Use this file first when AVRCP command transport failures appear; it defines fundamental signaling assumptions.
- Check role prerequisites carefully: many downstream tests implicitly assume both CT and TG enablement.
