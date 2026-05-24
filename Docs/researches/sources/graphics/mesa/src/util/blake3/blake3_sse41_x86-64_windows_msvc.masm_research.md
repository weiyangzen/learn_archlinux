# Research: sources/graphics/mesa/src/util/blake3/blake3_sse41_x86-64_windows_msvc.masm

Source group: `group-021778-eb2d24cd4e5f`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/graphics/mesa/src/util/blake3/blake3_sse41_x86-64_unix.S`

- **Purpose**
  - SSE4.1 hand-written x86-64 implementation of core BLAKE3 routines for Unix-like targets.
  - Exports three entry points (and underscore aliases): `blake3_hash_many_sse41`, `blake3_compress_in_place_sse41`, `blake3_compress_xof_sse41`.

- **Important symbols / configuration**
  - Function symbols are marked with `HIDDEN` + `.global`; visibility behavior comes from `mesa_blake3_visibility.h`.
  - Optional CET landing op (`_CET_ENDBR`) is inserted when CET headers/macros are available.
  - `.note.GNU-stack` and `.rodata` constants included for ELF/Linux hygiene and constants.
  - Key constants: `BLAKE3_IV*`, `ROT16`, `ROT8`, `BLAKE3_BLOCK_LEN`, `ADD0/ADD1`, `CMP_MSB_MASK`.

- **Dependencies**
  - Requires SSE4.1 instructions (`pshufb`, `pblendw`, etc.) and x86-64 ABI.
  - Depends on assembler preprocessing/macros from `mesa_blake3_visibility.h`.
  - Consumed by dispatch/C wrapper code (not shown here) selecting SIMD backend.

- **Integration role**
  - Fast-path backend for hash tree/compression operations when SSE4.1 is available and enabled by build/dispatch.
  - Implements multi-input lane processing (`hash_many`) with 4-way vectorization plus 2-way/1-way tail paths.

- **Risks**
  - Extremely low-level and unrolled; hard to review or modify safely.
  - ABI/calling-convention assumptions are strict; any mismatch in caller prototypes is catastrophic.
  - Side effects of platform features (CET, assembler syntax variants, symbol naming) can break builds subtly.

- **Study notes**
  - Structure is: prologue/save → counter/flags setup → 4-lane loop → 2-lane fallback → 1-lane fallback → epilogue.
  - Compare with GNU/MSVC Windows variants to isolate algorithm vs ABI glue.
  - Constants and rotate/shuffle sequences map directly to BLAKE3 G-function rounds.

---

## `sources/graphics/mesa/src/util/blake3/blake3_sse41_x86-64_windows_gnu.S`

- **Purpose**
  - Same SSE4.1 algorithmic backend as Unix file, adapted to Win64 calling convention for GNU assembler toolchains (MinGW).

- **Important symbols / configuration**
  - Exports the same six public names (`foo` + `_foo` aliases).
  - Uses `.rdata` for constants instead of `.rodata`.
  - Saves/restores non-volatile XMM registers (`xmm6`–`xmm15`) per Win64 ABI.
  - Stack frame is larger than Unix variant due to Win64 register preservation and shadow-space/arg access patterns.

- **Dependencies**
  - SSE4.1-capable CPU.
  - GNU assembler syntax on Windows (`.intel_syntax noprefix`).
  - Build selection in Meson for non-MSVC Windows builds.

- **Integration role**
  - Windows GNU path for BLAKE3 SIMD acceleration, parallel to Unix and MSVC equivalents.

- **Risks**
  - Duplicate large assembly body across platforms increases divergence risk.
  - Win64 ABI requirements (callee-saved XMM regs, stack offsets for extra args) are easy failure points if edited.

- **Study notes**
  - Algorithmic core appears intentionally near-identical to Unix for correctness parity.
  - Main differences are entry/exit ABI scaffolding, argument remapping (`rcx/rdx/r8/r9`), and constant section directives.

---

## `sources/graphics/mesa/src/util/blake3/blake3_sse41_x86-64_windows_msvc.masm`

- **Purpose**
  - MSVC/MASM-formatted implementation of the same SSE4.1 BLAKE3 routines for Windows MSVC toolchains.

- **Important symbols / configuration**
  - MASM syntax (`PROC/ENDP`, segment directives `_TEXT`, `_RDATA`).
  - Exports both decorated/underscore variants for compatibility.
  - Explicit labels (`outerloop4`, `innerloop4`, `final3blocks`, etc.) make control flow clearer than numeric local labels.
  - Constant tables mirror GNU/Unix variants.

- **Dependencies**
  - MASM language support in build system.
  - Win64 ABI (non-volatile XMM save/restore + register/stack arg conventions).
  - SSE4.1 CPU features.

- **Integration role**
  - Preferred SIMD backend for Windows+MSVC when Meson can add `masm`; otherwise build disables x86 SIMD paths.

- **Risks**
  - Third copy of large hand-optimized routine magnifies maintenance cost.
  - MASM/GAS syntax drift can introduce silent behavior differences between Windows toolchains.
  - Build fallback behavior (disable SIMD) can create large perf deltas depending on CI/packager environment.

- **Study notes**
  - This file is useful as a “readable control-flow map” for the same algorithm in GNU files.
  - Validate parity by focusing on: message permutation between rounds, final XOR/feed-forward, and lane transpose/writeback.

---

## `sources/graphics/mesa/src/util/blake3/mesa_blake3_visibility.h`

- **Purpose**
  - Small portability macro to mark assembly symbols hidden/private across platforms.

- **Important symbols / configuration**
  - `HIDDEN` resolves to:
    - ` .private_extern` on Apple.
    - ` .hidden` elsewhere.

- **Dependencies**
  - Included by assembly files that need consistent symbol visibility directives.

- **Integration role**
  - Keeps BLAKE3 internal symbols from being exported unnecessarily, matching library hidden-visibility policy.

- **Risks**
  - Minimal; platform-specific assembler directive compatibility is the main concern.

- **Study notes**
  - This header is preprocessing glue for `.S` files; not used by MASM `.masm` sources.

---

## `sources/graphics/mesa/src/util/blake3/meson.build`

- **Purpose**
  - Chooses which BLAKE3 sources (portable C vs arch-specific SIMD asm/C) are compiled based on platform, compiler, and CPU.

- **Important symbols / configuration**
  - Base files: `blake3.c`, `blake3_dispatch.c`, `blake3_portable.c`.
  - `blake3_x86_no_simd_defs`: disables SSE2/SSE4.1/AVX2/AVX512 in C when asm path unavailable.
  - Windows split:
    - MSVC + Ninja + `add_languages('masm')` → include `.masm` SIMD files.
    - Otherwise MSVC fallback disables x86 SIMD.
    - Non-MSVC Windows → include GNU `.S` SIMD files.
  - Unix x86_64:
    - x32 ABI (`sizeof(void*)==4`) disables asm SIMD.
    - otherwise include Unix `.S` SIMD files.
  - `aarch64` little-endian adds `blake3_neon.c`.
  - Builds static library with `gnu_symbol_visibility : 'hidden'`.

- **Dependencies**
  - Meson backend/toolchain capabilities (notably MASM availability and backend choice).
  - Host/target machine detection (`cpu_family`, endianness, pointer size).

- **Integration role**
  - Central gatekeeper for performance portability: decides whether high-performance SIMD backends are present.

- **Risks**
  - Toolchain/backend nuance (MSVC + non-Ninja) can silently drop SIMD and hurt performance.
  - x86 32-bit path intentionally lacks SIMD due to Meson per-file flag limits.
  - Conditional complexity can cause platform regressions if modified without matrix testing.

- **Study notes**
  - Key operational behavior: dispatch code exists, but build-time inclusion determines which SIMD backends dispatch can actually call.
  - For performance investigations, first confirm which branch this Meson logic took on the target build.

