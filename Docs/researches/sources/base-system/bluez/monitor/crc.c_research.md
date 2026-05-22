# Research: sources/base-system/bluez/monitor/crc.c

## Purpose
Implements CRC24 operations used by monitor low-level packet processing.

## Important Symbols / Config
- `crc24_bit_reverse(uint32_t value)`: bit order reversal over 24-bit domain.
- `crc24_calculate(uint32_t preset, const uint8_t *data, uint8_t len)`: forward CRC computation.
- `crc24_reverse(uint32_t crc, const uint8_t *data, uint8_t len)`: reverse/backtracking computation.
- Polynomials embedded as constants (`0x5a6000`, `0xb4c000`) per algorithm direction.

## Dependencies
- Only `crc.h`; standalone arithmetic implementation.

## Integration Role
- Utility module for link-layer diagnostics/verification where CRC reconstruction is needed.

## Risks
- Assumes 24-bit width discipline in callers; no explicit input validation.
- Bitwise loops prioritize clarity over throughput (acceptable for monitor tooling).

## Study Notes
- Reverse function processes data from tail to head, useful for reconstructing initial states.
