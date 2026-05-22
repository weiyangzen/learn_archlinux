# Research: sources/base-system/btrfs-progs/kernel-lib/mktables.c

## Purpose
Build-time generator program that emits RAID6 Galois Field lookup tables as C source.

## Important symbols/config
- GF math helpers: `gfmul(a,b)`, `gfpow(a,b)` over GF(2^8) polynomial arithmetic.
- `main(...)` prints C definitions for:
  - `raid6_gfmul[256][256]`
  - `raid6_vgfmul[256][32]`
  - `raid6_gfexp[256]`
  - `raid6_gfinv[256]`
  - `raid6_gfexi[256]`

## Dependencies
- Standard C libs: `stdio.h`, `inttypes.h`.
- Intended for build tooling, not runtime library linkage.

## Integration role
Supplies precomputed tables used by RAID56 recovery/syndrome code (`raid56.c` and declarations in `raid56.h`).

## Risks
- If generator output and committed/generated table source diverge, recovery math may silently break.
- Build pipeline must ensure deterministic execution and table refresh when algorithm changes.

## Study notes
This file is part of data-generation infrastructure; validate against known-good kernel tables when changing GF arithmetic.
