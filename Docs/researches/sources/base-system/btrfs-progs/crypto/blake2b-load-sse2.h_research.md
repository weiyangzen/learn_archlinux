# Research: sources/base-system/btrfs-progs/crypto/blake2b-load-sse2.h

## Purpose
SSE2 message schedule macros for BLAKE2b compression.

## Important symbols/config
- Provides `LOAD_MSG_<round>_<step>(b0,b1)` for rounds 0..11.
- Uses scalar `m0..m15` words and builds paired 128-bit lanes via `_mm_set_epi64x`.

## Dependencies
- Included by `blake2b-sse2.c`; requires SSE2 intrinsics environment.

## Integration role
- Supplies per-round message word ordering to the common round macro framework in `blake2b-round.h`.

## Risks
- Pure macro contracts; caller-side name/typing mismatches produce confusing compile failures.

## Study notes
- Mirrors reference sigma schedule directly; useful baseline when debugging SSE paths.
