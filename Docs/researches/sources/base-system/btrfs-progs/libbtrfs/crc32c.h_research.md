# Research: sources/base-system/btrfs-progs/libbtrfs/crc32c.h

## Purpose
Public CRC32C header for libbtrfs users, exposing checksum APIs and a convenience macro.

## Important Symbols / Config
- `uint32_t crc32c_le(uint32_t seed, unsigned char const *data, uint32_t length);`
- `void crc32c_optimization_init(void);`
- `#define crc32c(seed, data, length) ...`: wrapper macro casting payload to `unsigned char const *`.

## Dependencies
- Standard `<inttypes.h>` for fixed-width integer types.
- Paired implementation: `crc32c.c`.

## Integration Role
Consumed by code needing CRC32C checksumming without embedding algorithm details (e.g., send stream CRC verification).

## Risks
- Macro form can hide type conversions and evaluate arguments as passed; callers should avoid side-effect expressions.
- No namespace isolation beyond include guard and symbol names.

## Study Notes
- API is intentionally minimal.
- Optimization initialization is separate, so callers/initialization paths can choose when to probe hardware support.
