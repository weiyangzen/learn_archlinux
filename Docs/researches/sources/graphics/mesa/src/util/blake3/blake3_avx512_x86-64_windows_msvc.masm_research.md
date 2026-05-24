# Research: sources/graphics/mesa/src/util/blake3/blake3_avx512_x86-64_windows_msvc.masm

Source group: `group-021776-de6c3bb85f72`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/graphics/mesa/src/util/blake3/blake3_avx512_x86-64_windows_gnu.S`
- **Purpose:** GNU/MinGW-style x86-64 Windows AVX-512 assembly for BLAKE3 fast paths: `blake3_hash_many_avx512`, `blake3_compress_in_place_avx512`, `blake3_compress_xof_avx512`.
- **Key symbols:** Exports both underscore/non-underscore names (Windows toolchain compatibility). Uses constants in `.rdata`: `INDEX0/1`, `ADD0/1/16`, `BLAKE3_BLOCK_LEN`, `BLAKE3_IV_*`.
- **Core behavior:**  
  - `hash_many`: highly unrolled 16-way SIMD compression, then tail handling for 8/4/2/1 inputs.  
  - `compress_in_place`: single-block CV update (32-byte output in-place).  
  - `compress_xof`: produces 64-byte XOF block (state xor + cv xor half).
- **ABI/config details:** Windows x64 calling convention handling (register moves + stack arg reads), preserves callee-saved GPRs/XMM6–XMM15, uses `vzeroupper` on exit from wide path.
- **Dependencies/integration:** Called via `blake3_dispatch.c` when AVX-512 is detected and `BLAKE3_NO_AVX512` is not set; prototypes in `blake3_impl.h`.
- **Risks:** Extremely large hand-written/unrolled assembly is hard to audit; counter/flag tail-path correctness and ABI stack offsets are fragile; AVX-512 feature/OS-state assumptions must exactly match runtime gating.
- **Study notes:** Compare outputs against `blake3_portable.c` for mixed `flags_start/flags_end`, non-incrementing counters, and partial lane masks (tail paths 8/4/2/1).

## FILE: `sources/graphics/mesa/src/util/blake3/blake3_avx512_x86-64_windows_msvc.masm`
- **Purpose:** MSVC `ml64`-syntax counterpart of the Windows AVX-512 assembly fast paths.
- **Key symbols:** Same public API surface and constants as GNU file; same three exported operations (`hash_many`, `compress_in_place`, `compress_xof`).
- **Notable config differences:** Contains explicit `ml64` workarounds where assembler lacks EVEX memory-broadcast syntax (commented `XXX` with register-broadcast substitutions).
- **Core behavior:** Functionally mirrors GNU `.S`: 16-way vector path plus 8/4/2/1 remainder handling, identical round structure and output transposition.
- **Dependencies/integration:** Selected by build system for MSVC toolchains; runtime dispatch still happens in `blake3_dispatch.c`.
- **Risks:** Dual-source maintenance burden (GNU+MASM) can drift semantically; assembler workaround regions are high-risk for accidental mismatch/perf regression.
- **Study notes:** Diff this file against GNU variant by logical blocks (prologue, round core, tail handlers, constants) to detect unintended divergence.

## FILE: `sources/graphics/mesa/src/util/blake3/blake3_dispatch.c`
- **Purpose:** Runtime SIMD feature detection and dispatch layer for BLAKE3 compression/hash entry points.
- **Important symbols/config:**  
  - CPU feature enum: `SSE2`, `SSSE3`, `SSE41`, `AVX`, `AVX2`, `AVX512F`, `AVX512VL`.  
  - Cached global `g_cpu_features` with optional atomics (`BLAKE3_ATOMICS`).  
  - `cpuid`, `cpuidex`, `xgetbv` helpers.
- **Dispatch rules:**  
  - `compress_in_place`/`compress_xof`: AVX512VL → SSE4.1 → SSE2 → portable.  
  - `hash_many`: requires both `AVX512F|AVX512VL`, then AVX2, SSE4.1, SSE2, NEON, portable.  
  - `simd_degree`: returns 16/8/4/1 by detected backend.  
  - `xof_many`: AVX-512 many-block path disabled on `_WIN32`; otherwise loops with `compress_xof`.
- **Dependencies/integration:** Central glue between public API and implementation files (`*_portable.c`, `*_sse2.c`, AVX2/AVX512 asm, `blake3_neon.c`).
- **Risks:** If `BLAKE3_ATOMICS=0`, cached feature init may race under heavy multithreading (noted in source); CPUID/XGETBV gating correctness is critical for avoiding illegal instructions.
- **Study notes:** Validate dispatch matrix in tests by forcing feature masks (with `BLAKE3_TESTING`) and `BLAKE3_NO_*` compile-time flags.

## FILE: `sources/graphics/mesa/src/util/blake3/blake3_impl.h`
- **Purpose:** Internal shared definitions, platform configuration, utility inlines, and backend declarations.
- **Important symbols/configuration:**  
  - Internal flags enum (`CHUNK_START`, `CHUNK_END`, `PARENT`, `ROOT`, etc.).  
  - Arch macros: `IS_X86`, `IS_X86_64`, `IS_AARCH64`; auto `BLAKE3_USE_NEON`.  
  - `MAX_SIMD_DEGREE` and `MAX_SIMD_DEGREE_OR_2`.  
  - Constants: `IV[8]`, `MSG_SCHEDULE[7][16]`.
- **Utility functions:** bit helpers (`highest_one`, `popcnt`, `round_down_to_power_of_2`), endian-safe `load32/store32`, key/block loaders, CV serializer.
- **Integration role:** Declares all backend entry points used by dispatch; defines cross-file contracts for function signatures and compile-time feature switches (`BLAKE3_NO_*`).
- **Risks:** Macro-controlled behavior can diverge across toolchains/targets; incorrect arch macro detection would silently pick wrong backend paths.
- **Study notes:** Treat this header as the canonical ABI/spec for backends; verify each backend conforms to declared semantics and output layout.

## FILE: `sources/graphics/mesa/src/util/blake3/blake3_neon.c`
- **Purpose:** ARM NEON implementation focused on `hash_many` acceleration (4-way), with portable fallback for single-stream compression.
- **Important symbols:** vector helpers (`add_128`, `rot*`, `transpose_vecs_128`), `round_fn4`, `blake3_hash4_neon`, `blake3_hash_many_neon`.
- **Notable design points:**  
  - Big-endian ARM explicitly unsupported (`#error`).  
  - `rot8_128` uses compiler-specific shuffle builtins for speed, fallback to shifts.  
  - `hash_one_neon` calls `blake3_compress_in_place_portable` (TODO comment says NEON compress may not help).
- **Dependencies/integration:** Enabled via `BLAKE3_USE_NEON==1`; selected from dispatch only when x86 paths are unavailable.
- **Risks:** Performance/behavior depends on compiler builtin support and version checks; missing NEON `compress` means scalar fallback in some paths may reduce consistency/perf expectations.
- **Study notes:** Benchmark `hash_many_neon` vs portable on target ARM cores; verify shuffle-based rotates across Clang/GCC variants.

## FILE: `sources/graphics/mesa/src/util/blake3/blake3_portable.c`
- **Purpose:** Scalar, architecture-independent reference implementation for all core primitives.
- **Important symbols:** `g`, `round_fn`, `compress_pre`, `blake3_compress_in_place_portable`, `blake3_compress_xof_portable`, `blake3_hash_many_portable`.
- **Core behavior:** Implements 7-round BLAKE3 mixing using `MSG_SCHEDULE`; shared compression prelude then in-place CV or 64-byte XOF output derivation.
- **Dependencies/integration:** Baseline fallback used by dispatch on unsupported SIMD targets and used indirectly by NEON single-input helper.
- **Risks:** Least risky for correctness but likely slowest path; any bug here contaminates validation reference for SIMD paths.
- **Study notes:** Use this as oracle for backend differential tests; verify edge conditions (`flags_start/end`, `increment_counter=false`, varying `blocks`).

## FILE: `sources/graphics/mesa/src/util/blake3/blake3_sse2.c`
- **Purpose:** SSE2 x86 backend implementing compress/compress_xof and 4-way `hash_many`.
- **Important symbols:** SIMD helpers (`rot*`, `g1/g2`, `diagonalize/undiagonalize`, `transpose_msg_vecs`), `compress_pre`, `blake3_hash4_sse2`.
- **Key implementation details:**  
  - Uses lane shuffles/unpacks to emulate BLAKE3 schedule permutations.  
  - Includes custom `blend_epi16` helper (SSE2-compatible replacement for later ISA blend ops).  
  - Processes 4 inputs in parallel (`DEGREE=4`) then scalar-with-SSE2 fallback for leftovers.
- **Dependencies/integration:** Dispatch fallback when AVX2/AVX512/SSE4.1 unavailable; prototypes in `blake3_impl.h`.
- **Risks:** Complex shuffle algebra is correctness-sensitive; signed-compare carry trick in counter increment logic should be regression-tested on wrap boundaries.
- **Study notes:** Prioritize test vectors around counter high/low carry transitions and compare `hash4_sse2` outputs to portable per block/flag mode.

