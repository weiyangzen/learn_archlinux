# Research: sources/base-system/btrfs-progs/crypto/hash.c

## Purpose
Unified hash abstraction layer mapping generic functions to CRC32C/XXH64/SHA256/BLAKE2b implementations across crypto providers.

## Important symbols/config
- Always-available wrappers: `hash_crc32c`, `hash_xxhash`, `hash_init_crc32c`.
- Provider-dependent blocks selected by `CRYPTOPROVIDER_*` macros.
- Builtin provider initializes accelerators (`crc32c_init_accel`, `blake2_init_accel`, `sha256_init_accel`) and uses local implementations.
- External provider paths: libgcrypt, libsodium, libkcapi, Botan, OpenSSL.

## Dependencies
- Internal: `crc32c.h`, `xxhash.h`, `sha.h`, `blake2.h`.
- Optional external crypto libraries according to build config.

## Integration role
- Entry point consumed by higher-level code and by test/benchmark tools.

## Risks
- Several provider branches allocate context per call incorrectly or non-persistently (for example OpenSSL `EVP_MD_CTX *ctx = NULL` local variable), causing repeated allocations and potential leaks.
- Error handling is inconsistent (some branches `exit(1)`, others return status).

## Study notes
- If provider abstraction is extended, standardize context lifecycle and return-code semantics first.
