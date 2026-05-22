# Research: sources/base-system/btrfs-progs/crypto/blake2.h

## Purpose
Public API and ABI structures for BLAKE2b hashing and accelerator hooks.

## Important symbols/config
- Constants: `BLAKE2B_BLOCKBYTES`, `BLAKE2B_OUTBYTES`, `BLAKE2B_KEYBYTES`, `BLAKE2B_SALTBYTES`, `BLAKE2B_PERSONALBYTES`.
- Types: `blake2b_state`, `blake2bp_state`, packed `blake2b_param`.
- Compile-time size guard: `BLAKE2_DUMMY_2` ensures param struct is 64 bytes.
- APIs: `blake2b_init*`, `blake2b_update`, `blake2b_final`, one-shot `blake2b`, and `blake2_init_accel()`.
- Exported SIMD symbols for warning suppression and dispatch targets.

## Dependencies
- `<stddef.h>`, `<stdint.h>`; compiler packing attributes.

## Integration role
- Contract used by `hash.c` builtin provider and by SIMD modules.

## Risks
- Struct packing assumptions are ABI-critical; non-conforming compilers can break state/param layout.

## Study notes
- Runtime code currently uses 256-bit BLAKE2b output via `CRYPTO_HASH_SIZE_MAX` (32 bytes).
