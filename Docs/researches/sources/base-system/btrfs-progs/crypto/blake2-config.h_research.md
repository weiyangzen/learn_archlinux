# Research: sources/base-system/btrfs-progs/crypto/blake2-config.h

## Purpose
Compile-time CPU feature normalization for BLAKE2 SIMD backends.

## Important symbols/config
- `HAVE_SSE2`, `HAVE_SSSE3`, `HAVE_SSE41`, `HAVE_AVX`, `HAVE_AVX2`, `HAVE_XOP` are derived from compiler predefined macros.
- Feature implication chain promotes higher ISA to lower prerequisites (for example AVX2 -> AVX -> SSE4.1 -> SSSE3 -> SSE2).

## Dependencies
- No local includes; depends on compiler architecture/ISA defines.

## Integration role
- Included by SIMD compression units (`blake2b-sse2.c`, `blake2b-sse41.c`, `blake2b-avx2.c`) to gate code paths.

## Risks
- Compile-time detection may differ from runtime CPU support if binaries are moved across machines; runtime dispatch in `blake2b-ref.c` mitigates this.

## Study notes
- Keep this file aligned with build flags (`HAVE_CFLAG_m*`) used by runtime dispatch to avoid dead or missing optimized paths.
