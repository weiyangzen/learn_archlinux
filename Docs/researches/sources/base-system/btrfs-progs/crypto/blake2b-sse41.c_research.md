# Research: sources/base-system/btrfs-progs/crypto/blake2b-sse41.c

## Purpose
SSE4.1-accelerated BLAKE2b compression implementation.

## Important symbols/config
- Enabled under `HAVE_SSE41`.
- Loads eight 128-bit message chunks (`m0..m7`) and executes 12 `ROUND` macros.
- Entry point: `blake2b_compress_sse41`.

## Dependencies
- `blake2.h`, `blake2-impl.h`, `blake2-config.h`.
- Intrinsics: SSE2/SSSE3/SSE4.1 (+ optional XOP).
- Macro headers: `blake2b-load-sse41.h`, `blake2b-round.h`.

## Integration role
- Preferred x86 SIMD path when AVX2 is absent but SSE4.1 exists.

## Risks
- Conditional intrinsics usage must match compile flags and runtime feature detection.

## Study notes
- Shares most logic with SSE2 variant; key difference is message schedule packing strategy.
