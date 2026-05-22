# Research: sources/base-system/btrfs-progs/crypto/blake2b-round.h

## Purpose
Shared SIMD round/diagonalization macro framework for SSE2/SSE4.1 BLAKE2b compressors.

## Important symbols/config
- Load/store helpers (`LOADU`, `STOREU`) and rotate abstraction `_mm_roti_epi64`.
- Core macros: `G1`, `G2`, `DIAGONALIZE`, `UNDIAGONALIZE`, `ROUND(r)`.
- Alternate implementations when SSSE3 is unavailable.

## Dependencies
- Requires SIMD intrinsics headers and per-ISA `LOAD_MSG_*` macros from includers.

## Integration role
- Avoids duplication between `blake2b-sse2.c` and `blake2b-sse41.c` by centralizing round logic.

## Risks
- Macro side effects and implicit temporaries (`t0`, `t1`, `r16`, `r24`) make maintenance fragile.

## Study notes
- This file is performance-critical and intentionally low-level; validate with assembly diff and vectests after edits.
