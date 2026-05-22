# Research: sources/base-system/btrfs-progs/crypto/blake2b-avx2.c

## Purpose
AVX2-accelerated BLAKE2b compression function implementation.

## Important symbols/config
- Enabled under `HAVE_AVX2`.
- Vector macros for load/store/xor/add/rotates (`ROT16`, `ROT24`, `ROT32`, `ROT63`).
- Round macros: `BLAKE2B_G1_V1`, `BLAKE2B_G2_V1`, diagonalization macros.
- Message schedule loading selected by `PERMUTE_WITH_SHUFFLES` (default), optional gather/simple variants.
- Entry point: `blake2b_compress_avx2(blake2b_state*, const uint8_t[128])`.

## Dependencies
- `blake2.h`, `blake2-impl.h`, `blake2-config.h`, `<immintrin.h>`.
- Includes one of `blake2b-load-avx2*.h` for schedule materialization.

## Integration role
- Used by runtime dispatch in `blake2b-ref.c` when AVX2 is available.

## Risks
- Heavy macro metaprogramming is hard to audit and easy to break with minor edits.
- AVX2 codegen and alignment assumptions are compiler/target sensitive.

## Study notes
- Treat this file and AVX2 load headers as a unit; benchmark and vectest together after any change.
