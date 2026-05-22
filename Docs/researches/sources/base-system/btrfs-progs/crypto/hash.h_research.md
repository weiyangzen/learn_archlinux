# Research: sources/base-system/btrfs-progs/crypto/hash.h

## Purpose
Public facade for hash operations used by the btrfs-progs codebase.

## Important symbols/config
- `CRYPTO_HASH_SIZE_MAX` fixed at 32 bytes.
- APIs: `hash_crc32c`, `hash_xxhash`, `hash_sha256`, `hash_blake2b`, `hash_init_accel`, `hash_init_crc32c`.

## Dependencies
- `kerncompat.h`, `<stddef.h>`.

## Integration role
- Normalizes digest interfaces for callers independent of actual backend/provider.

## Risks
- Fixed max size assumes 32-byte outputs; callers must know per-algorithm effective digest length (CRC32C=4, XXH64=8).

## Study notes
- Good candidate for explicit digest-size query helpers to reduce caller assumptions.
