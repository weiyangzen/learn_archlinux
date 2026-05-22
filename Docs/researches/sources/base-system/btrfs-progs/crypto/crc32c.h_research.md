# Research: sources/base-system/btrfs-progs/crypto/crc32c.h

## Purpose
Public CRC32C interface used across the crypto/hash layer.

## Important symbols/config
- Functions: `crc32c_le()`, `crc32c_init_accel()`.
- Convenience macro: `crc32c(seed, data, length)` casts pointer to expected type.

## Dependencies
- `<inttypes.h>` for integer types.

## Integration role
- Included by `hash.c` and any direct CRC32C consumers.

## Risks
- Macro wrapper hides signedness/cast behavior; callers should pass byte buffers intentionally.

## Study notes
- Semantics are little-endian CRC32C, with caller controlling initial seed/final xor behavior.
