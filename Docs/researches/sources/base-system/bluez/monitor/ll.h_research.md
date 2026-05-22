# Research: `sources/base-system/bluez/monitor/ll.h`

## Purpose
Public API for BLE Link Layer and LLCP decode functions.

## Important symbols/config
- `void ll_packet(uint16_t frequency, const void *data, uint8_t size, bool padded);`
- `void llcp_packet(const void *data, uint8_t size, bool padded);`

## Dependencies
- Uses fixed-width integer types and `bool` from compile context.

## Integration role
Called from packet/simulator decode paths to parse raw Link Layer data and nested control PDUs.

## Risks
- Header omits explicit includes for `bool`; relies on include ordering in translation units.

## Study notes
- `padded` parameter is semantically important for payload-size validation behavior in `llcp_packet`.

