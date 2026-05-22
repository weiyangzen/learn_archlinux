# Research: sources/base-system/bluez/src/shared/pcap.h

## Purpose
Public interface/constants for shared PCAP reader helper.

## Important symbols/config
- Link-type constants: `PCAP_TYPE_USER0`, `PCAP_TYPE_PPI`, `PCAP_TYPE_BLUETOOTH_LE_LL`.
- Opaque `struct pcap` and read APIs (`pcap_read`, `pcap_read_ppi`).

## Dependencies
- Standard integer/time headers.

## Integration role
Allows trace-consuming modules to parse captures without reimplementing basic PCAP framing.

## Risks
- Header alone does not describe endianness/format constraints; callers must infer from implementation behavior.

## Study notes
- API returns trimmed lengths based on provided buffer size.
