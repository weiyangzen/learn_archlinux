# Research: sources/graphics/mesa/src/util/blake3/blake3_avx512_x86-64_unix.S

Source group: `group-021775-be96ed7b9927`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/graphics/mesa/src/util/blake3/blake3_avx512.c`

- Purpose: Intrinsics-based AVX-512 implementation of BLAKE3 core primitives (`compress`, `hash_many`, `xof_many`) with vector widths for 4/8/16-way parallel hashing plus scalar fallback path inside same TU.
- Important symbols/configuration:  
  - Entry points: `blake3_compress_xof_avx512`, `blake3_compress_in_place_avx512`, `blake3_hash_many_avx512`, `blake3_xof_many_avx512`.  
  - Round kernels: `round_fn4`, `round_fn8`, `round_fn16` (7 rounds, BLAKE3 schedule via `MSG_SCHEDULE`).  
  - Data layout transforms: `transpose_vecs_128/256/512`, `transpose_msg_vecs4/8/16`.  
  - Counter loaders: `load_counters4/8/16` (different carry handling strategies per lane width).  
  - Uses `IV`, `BLAKE3_BLOCK_LEN`, `BLAKE3_OUT_LEN`, flags (`flags_start`, `flags_end`) from `blake3_impl.h`.
- Dependencies: Requires x86 SIMD intrinsics from `<immintrin.h>` and shared BLAKE3 definitions/helpers (`load_block_words`, `counter_low/high`, schedule/constants) from `blake3_impl.h`.
- Integration role: High-performance backend used by upper-level BLAKE3 dispatcher for batched leaf/chunk hashing and XOF block generation; processes largest parallel width first (16 → 8 → 4 → 1).
- Risks:  
  - ISA coupling is broad (AVX-512 + VL-style intrinsics + mask/cvt ops), so build/runtime feature gating must be correct.  
  - Highly duplicated round logic across 4/8/16 paths increases maintenance and bug-fix drift risk.  
  - Counter and transpose code are correctness-critical; off-by-one or lane-order mistakes would silently corrupt digests.
- Study notes:  
  - Read `round_fn16` first, then compare 8/4 versions to see same algorithm at different lane counts.  
  - Trace `transpose_msg_vecs*` + `transpose_vecs_*` to understand memory layout conversion between “per-input contiguous” and “per-word SIMD lanes”.  
  - Tail strategy in `hash_many`/`xof_many` is straightforward width-decomposition and is a good correctness checkpoint.

## FILE: `sources/graphics/mesa/src/util/blake3/blake3_avx512_x86-64_unix.S`

- Purpose: Hand-written/assembled AVX-512 x86-64 Unix implementation of the same public BLAKE3 AVX-512 API, optimized beyond the C intrinsics path for throughput and tail handling.
- Important symbols/configuration:  
  - Exported symbols (with and without leading underscore): `blake3_hash_many_avx512`, `blake3_compress_in_place_avx512`, `blake3_compress_xof_avx512`, `blake3_xof_many_avx512`.  
  - Visibility control via `mesa_blake3_visibility.h` and `HIDDEN` annotations.  
  - CET compatibility hooks (`_CET_ENDBR`), `.note.GNU-stack`, Intel syntax, 64-byte stack alignment for ZMM operations.  
  - `.rodata` constants: `INDEX0/INDEX1` (transpose permutations), `ADD0/ADD1/ADD16` (counter deltas), `BLAKE3_IV_*`, `BLAKE3_BLOCK_LEN`.
- Dependencies: GNU/Clang assembler support for AVX-512 instructions, SysV x86-64 calling convention assumptions, and Mesa symbol-visibility macros; optional CET headers.
- Integration role: Drop-in ABI-level fast path for Unix x86-64 builds; includes internal width-decomposed loops (16/8/4/2/1) and directly writes output layout expected by higher-level BLAKE3 code.
- Risks:  
  - Very high maintenance burden and readability cost; correctness changes are hard to audit.  
  - ABI/platform sensitivity (register usage, stack argument for `outblocks`, underscore aliases for Apple/ELF differences).  
  - Potential divergence from C implementation if one side changes flags/counter/message schedule behavior.
- Study notes:  
  - Start from function prolog/epilog and argument mapping to confirm ABI understanding.  
  - Follow one width path end-to-end (`hash_many` 16-lane loop) before reading tail paths.  
  - Compare round instruction sequence against `round_fn16` in C to validate algorithmic equivalence.  
  - Constants section at bottom is key for understanding transpose/counter vector math.

