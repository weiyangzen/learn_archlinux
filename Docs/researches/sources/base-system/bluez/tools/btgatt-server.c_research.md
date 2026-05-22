# Research: sources/base-system/bluez/tools/btgatt-server.c

## Purpose
Interactive LE GATT server sample with dynamic GAP name characteristic, GATT Service Changed support, and optional Heart Rate service simulation.

## Important Symbols and Config
- Core object: `struct server` (ATT/GATT/db handles plus HR and Service Changed state).
- DB builders: `populate_gap_service`, `populate_gatt_service`, `populate_hr_service`.
- Runtime console commands: `notify`, `heart-rate on|off`, `services`, `set-sign-key`.
- Listener path: `l2cap_le_att_listen_and_accept()` with security and source type control.

## Dependencies
- BlueZ shared ATT/GATT server stack and timeout scheduler.
- LE ATT fixed CID socket accept path.

## Integration Role
- Reference server for client interoperability testing and ATT operation behavior (reads/writes/CCC/notifications/indications).

## Risks
- Heart-rate simulation uses timers and shared flags; state toggles can race with client CCC writes.
- Manual console parsing may accept invalid hex sequences.
- Service Changed behavior depends on CCC enable state and local service visibility toggles.

## Study Notes
- Device name is variable-length writable attribute with realloc-based storage.
- Heart-rate measurement notification payload updates periodically and includes optional energy field.
- Service visibility changes trigger Service Changed indication if enabled.
