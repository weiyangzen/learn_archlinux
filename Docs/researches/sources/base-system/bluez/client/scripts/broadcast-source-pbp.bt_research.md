# Research: sources/base-system/bluez/client/scripts/broadcast-source-pbp.bt

## Purpose
Sets up a broadcast source with Public Broadcast Profile (PBP) signaling in Extended Advertising before endpoint registration/configuration and transport acquisition.

## Important symbols/config
- `advertise.service 0x1856 0x00 0x00` adds PBP service data to EA.
- `advertise on`
- Sink/source endpoint registration: `endpoint.register 00001852-0000-1000-8000-00805f9b34fb 0x06`
- `endpoint.config ... 16_2_1` with interactive values including metadata `0x03 0x02 0x04 0x00`
- `transport.acquire /org/bluez/hci0/pac_bcast0/fd0`

## Dependencies
- BlueZ support for PBP advertisement service entry.
- LE Audio broadcast endpoint and transport objects.

## Integration role
Bridges advertising-layer signaling (PBP in EA) with broadcast stream setup so scanners can later reference BIS identity via advertised profile data.

## Risks
- Misordered operations could expose incomplete state; this script intentionally advertises early.
- Hardcoded service bytes and object paths reduce portability.

## Study notes
Unique in this set because it explicitly manipulates advertising service payload before stream acquisition.
