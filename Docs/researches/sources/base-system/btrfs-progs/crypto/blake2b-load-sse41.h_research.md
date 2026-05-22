# Research: sources/base-system/btrfs-progs/crypto/blake2b-load-sse41.h

## Purpose
SSE4.1/SSSE3 optimized message schedule macros for BLAKE2b rounds.

## Important symbols/config
- Defines `LOAD_MSG_<round>_<step>(b0,b1)` using `_mm_unpack*`, `_mm_alignr_epi8`, `_mm_blend_epi16`, and shuffles.
- Expects vector message fragments `m0..m7` (loaded 16-byte chunks).

## Dependencies
- Used by `blake2b-sse41.c`; relies on SSE4.1 intrinsics and sometimes SSSE3 helpers.

## Integration role
- Faster schedule construction than SSE2 scalar-word path; feeds `blake2b-round.h` round macros.

## Risks
- ISA mixing (SSE4.1/SSSE3) requires build/runtime gating consistency.

## Study notes
- Compare against SSE2 header for functional mapping; this one emphasizes instruction count reduction.
