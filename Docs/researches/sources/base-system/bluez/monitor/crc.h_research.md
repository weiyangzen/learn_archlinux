# Research: sources/base-system/bluez/monitor/crc.h

## Purpose
Declares CRC24 helper functions used in monitor decoding paths.

## Important Symbols / Config
- `uint32_t crc24_bit_reverse(uint32_t value);`
- `uint32_t crc24_calculate(uint32_t preset, const uint8_t *data, uint8_t len);`
- `uint32_t crc24_reverse(uint32_t crc, const uint8_t *data, uint8_t len);`

## Dependencies
- `<stdint.h>`.

## Integration Role
- Shared utility interface for CRC-related analysis modules.

## Risks
- No namespace scoping beyond function names; collision risk is low but nonzero in large C builds.

## Study Notes
- Header directly mirrors implementation, no hidden state.
