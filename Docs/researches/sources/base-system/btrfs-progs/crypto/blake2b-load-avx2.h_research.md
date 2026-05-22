# Research: sources/base-system/btrfs-progs/crypto/blake2b-load-avx2.h

## Purpose
High-performance AVX2 shuffle/blend-based BLAKE2b message schedule macros.

## Important symbols/config
- Defines `BLAKE2B_LOAD_MSG_<round>_<step>` using unpack/alignr/blend/shuffle operations.
- Requires broadcasted vectors `m0..m7` plus temporaries `t0`, `t1` from includer.

## Dependencies
- AVX2 intrinsics and caller context from `blake2b-avx2.c`.

## Integration role
- Default schedule source under `PERMUTE_WITH_SHUFFLES` for the AVX2 compressor.

## Risks
- Very dense macro logic; difficult to reason about without cross-checking against BLAKE2 sigma schedule.

## Study notes
- Any optimization changes should be validated with both correctness vectors and throughput counters.
