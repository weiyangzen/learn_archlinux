# Research: sources/base-system/btrfs-progs/crypto/blake2b-load-avx2-simple.h

## Purpose
Simple AVX2 message permutation macros for BLAKE2b rounds using `_mm256_set_epi64x`.

## Important symbols/config
- Defines `BLAKE2B_LOAD_MSG_<round>_<step>(b0)` for rounds 0..11.
- Assumes scalar message words `m0..m15` exist in caller scope.

## Dependencies
- AVX2 intrinsics context from includer (`blake2b-avx2.c`).

## Integration role
- Fallback/alternative schedule loader when shuffle or gather paths are not selected.

## Risks
- Macro names and caller variable contracts are implicit; accidental renaming breaks compile silently.

## Study notes
- Good reference for verifying schedule correctness because mapping is explicit and readable.
