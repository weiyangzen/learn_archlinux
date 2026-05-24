# Research: sources/graphics/mesa/src/util/blake3/blake3_sse2_x86-64_windows_msvc.masm

Source group: `group-021777-434cf9e2d2f1`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/graphics/mesa/src/util/blake3/blake3_sse2_x86-64_unix.S`

- **Purpose**
  - Hand-written x86-64 SSE2 implementation of core BLAKE3 paths for Unix/System V ABI:
    - `blake3_hash_many_sse2` (4-way parallel fast path + 2-way/1-way tails)
    - `blake3_compress_in_place_sse2`
    - `blake3_compress_xof_sse2`
- **Important symbols/config**
  - Visibility/export setup via `HIDDEN` + `.global` for both prefixed/unprefixed symbols (e.g. `_blake3_*` and `blake3_*`).
  - ELF/Linux stack note and optional CET `ENDBR` entry sequence (`_CET_ENDBR`).
  - Read-only constants: `BLAKE3_IV*`, `BLAKE3_BLOCK_LEN`, `ADD0/ADD1`, `CMP_MSB_MASK`, and blend masks.
- **Dependencies**
  - `mesa_blake3_visibility.h` macro contract.
  - CPU support: SSE2 baseline; uses `pshuf*`, `punpck*`, integer SIMD ops, prefetch.
  - Assumes external BLAKE3 calling convention/flag semantics from surrounding Mesa BLAKE3 code.
- **Integration role**
  - High-performance backend for Unix builds; implements same algorithmic interface as C/SSE4.1 and other ISA backends.
  - 4-input vectorized compression is the throughput-critical path for tree hashing.
- **Risks**
  - Extremely large unrolled assembly is hard to audit and easy to break when modifying ABI/signatures.
  - Stack/offset correctness is fragile; changes in prototype/order would silently corrupt behavior.
  - Symbol aliasing + platform conditionals can cause subtle link/visibility issues across toolchains.
- **Study notes**
  - Read as three kernels: `hash_many` (4-way/2-way/1-way), `compress_in_place`, `compress_xof`.
  - Track counter handling (`ADD0/ADD1` + `CMP_MSB_MASK`) separately from message schedule; this is key to understanding multi-input lane counters.
  - Compare against `blake3_sse41.c` round structure for algorithmic validation.

---

## `sources/graphics/mesa/src/util/blake3/blake3_sse2_x86-64_windows_gnu.S`

- **Purpose**
  - GNU assembler, Win64 ABI variant of the same SSE2 BLAKE3 routines (`hash_many`, `compress_in_place`, `compress_xof`).
- **Important symbols/config**
  - `.global` exports with both underscore/non-underscore names.
  - Saves/restores Win64 non-volatile SIMD regs (`xmm6`-`xmm15`) and GPRs (`rdi/rsi/rbx/rbp/r12-r15`) as required.
  - Uses `.rdata` constants mirroring Unix file.
- **Dependencies**
  - Win64 calling convention: first args in `rcx/rdx/r8/r9`, remaining on stack; code remaps into internal register usage.
  - GNU toolchain syntax/semantics on Windows (MinGW/clang-gnu style).
- **Integration role**
  - Provides ABI-correct SSE2 backend for Windows GNU builds; functionally parallel to Unix assembly backend.
- **Risks**
  - High ABI sensitivity: incorrect stack offsets for spilled args/flags/counter/output pointer would produce wrong hashes.
  - Dual maintenance burden with Unix and MASM versions; drift risk.
- **Study notes**
  - Best compared side-by-side with Unix file: algorithm body is near-identical; major differences are prologue/epilogue and argument plumbing.
  - Verify nonvolatile XMM preservation first when debugging Windows-only failures.

---

## `sources/graphics/mesa/src/util/blake3/blake3_sse2_x86-64_windows_msvc.masm`

- **Purpose**
  - MASM-syntax Win64 implementation of the same SSE2 BLAKE3 kernels, for MSVC toolchains.
- **Important symbols/config**
  - `PROC/ENDP`, `_TEXT` and `_RDATA` segments, `public` exports for underscore/non-underscore symbol forms.
  - Same constant table family (`BLAKE3_IV*`, masks, block length) in MASM `dd` format.
  - Explicit named loop labels (`outerloop4`, `innerloop4`, `final3blocks`, etc.) improve traceability vs numeric labels.
- **Dependencies**
  - MASM assembler syntax and MSVC ABI expectations.
  - Same external function signatures as other backends.
- **Integration role**
  - MSVC-compatible assembly backend; ensures Windows builds without GNU assembler still get optimized SSE2 BLAKE3.
- **Risks**
  - Triple-source duplication (Unix GNU asm, Windows GNU asm, Windows MASM) increases long-term consistency risk.
  - MASM syntax differences make automated diffing with GNU sources less straightforward.
- **Study notes**
  - Use this file as the “readable” Windows asm reference due to named labels, then map changes back to GNU version.
  - Confirm constant definitions match other backends exactly when reviewing any cryptographic fixes.

---

## `sources/graphics/mesa/src/util/blake3/blake3_sse41.c`

- **Purpose**
  - SSE4.1 intrinsic implementation of BLAKE3 compression and multi-input hashing (`DEGREE = 4`), serving as optimized C backend.
- **Important symbols/config**
  - Core primitives: `g1`, `g2`, `diagonalize`, `undiagonalize`, `round_fn`.
  - Compression entry points: `blake3_compress_in_place_sse41`, `blake3_compress_xof_sse41`.
  - Parallel path: `blake3_hash4_sse41`; scalar fallback path in same file via `hash_one_sse41`.
  - Counter lane setup: `load_counters` with per-lane increment mask/carry logic.
  - Depends on `MSG_SCHEDULE`, `IV`, constants/macros from `blake3_impl.h`.
- **Dependencies**
  - `<immintrin.h>` and SSE4.1/SSSE3-capable CPU features (`_mm_blend_epi16`, `_mm_shuffle_epi8`, etc.).
  - BLAKE3 constants and schedule from shared implementation header.
- **Integration role**
  - Portable high-performance implementation likely used when SSE4.1 is available and/or as a maintainable reference against assembly backends.
  - Handles both vectorized 4-way hashing and tail processing in one translation unit.
- **Risks**
  - Heavy manual unrolling and shuffle choreography are correctness-sensitive and hard to modify safely.
  - Subtle assumptions in lane ordering/transposition can cause silent hash mismatches if refactored.
  - Intrinsics depend on compiler codegen quality; performance can vary more than hand-tuned assembly.
- **Study notes**
  - `compress_pre` is a good algorithmic reference for the assembly kernels: same 7-round structure and message permutation behavior.
  - `transpose_msg_vecs` + `transpose_vecs` explain the 4-way lane layout used by `hash_many`.
  - For verification work, compare outputs of this file against SSE2 asm paths on randomized multi-input test vectors and edge flag combinations (`flags_start`/`flags_end`, counter increment on/off).

