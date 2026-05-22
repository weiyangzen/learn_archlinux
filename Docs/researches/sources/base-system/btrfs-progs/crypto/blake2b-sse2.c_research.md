# Research: sources/base-system/btrfs-progs/crypto/blake2b-sse2.c

## Purpose
SSE2-accelerated BLAKE2b compression implementation.

## Important symbols/config
- Enabled under `HAVE_SSE2`.
- Uses scalar `load64` into `m0..m15`, then shared `ROUND` macro sequence (12 rounds).
- Entry point: `blake2b_compress_sse2`.

## Dependencies
- `blake2.h`, `blake2-impl.h`, `blake2-config.h`.
- Intrinsics: `<emmintrin.h>` (+ optional SSSE3/XOP headers).
- Macro headers: `blake2b-load-sse2.h`, `blake2b-round.h`.

## Integration role
- Mid-tier acceleration path selected by runtime dispatch when AVX2/SSE4.1 unavailable.

## Risks
- Relies on exact compatibility between local variable naming and macro headers.

## Study notes
- Compare output with reference compressor for regression triage; schedule is explicit through scalar words.
