# Research: sources/base-system/bluez/unit/test-crc.c

## Purpose
Validates Bluetooth CRC24 helpers by checking known packet trailers and reverse-calculated presets.

## Important Symbols / Config
- `struct crc_data` = packet bytes + size + optional `crc_init` preset.
- Nine fixture packets (`packet_1`..`packet_9`) and corresponding test descriptors.
- `test_crc()`:
  - extracts packet CRC from last 3 bytes,
  - computes CRC using `crc24_calculate` over payload slice,
  - verifies reverse derivation via `crc24_reverse` and `crc24_bit_reverse`.
- `main` registers `/crc/1`..`/crc/9`.

## Dependencies
- `monitor/crc.h` CRC24 functions.
- BlueZ tester + GLib assertions.

## Integration Role
- Regression coverage for monitor-level packet integrity routines used in Bluetooth tracing/analysis contexts.
- Ensures both forward and reverse CRC logic stay consistent with fixture captures.

## Risks / Observations
- Payload offset assumptions (`packet + 4`, `size - 7`) are protocol-shape specific; fixture changes require careful recalculation.
- Mostly fixed-vector testing; no fuzz/randomized edge coverage.

## Study Notes
- Cases 8/9 explicitly chain `crc_init` from packet_7 trailer (`0xbe 0x1d 0x16`), useful for understanding continuation scenarios.
