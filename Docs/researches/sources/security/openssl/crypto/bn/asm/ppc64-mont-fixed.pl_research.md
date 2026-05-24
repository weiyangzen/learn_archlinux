# Research: sources/security/openssl/crypto/bn/asm/ppc64-mont-fixed.pl

Source group: `group-026830-68ff92e973ff`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/security/openssl/crypto/bn/asm/parisc-mont.pl`

- **Purpose**: Perl code generator for PA-RISC `bn_mul_mont` (Montgomery multiplication), with separate optimized paths for PA-RISC 1.1 and 2.0/2.0W.
- **Important symbols/config**:
  - Flavor-driven config: `$LEVEL`, `$SIZE_T`, `$BN_SZ`, `$FRAME_*`, load/store mnemonics.
  - Optional `opensslconf.h` probe for `SIXTY_FOUR_BIT` to select 64-bit BN limb handling in 32-bit builds.
  - Main emitted symbol: `bn_mul_mont`, return flag in `%r28` (`1` handled, `0` abort/unhandled).
  - Manual opcode emitters: `ldd/std/extrd/shrpd/sub` via `.WORD` for assembler compatibility.
- **Dependencies**:
  - Perl, PA-RISC assembler toolchain, optional `${dir}../../opensslconf.h`.
  - Uses `$ENV{CC} -Wa,-v` to detect GNU assembler and adjust emitted directives/syntax.
- **Integration role**: Backend big-number Montgomery multiply implementation for PA-RISC targets in OpenSSL BN asm dispatch.
- **Risks**:
  - Very high complexity and architecture-specific carry choreography.
  - 32-bit build constraints (`num` even, operand alignment checks) can force unhandled path.
  - Manual opcode encoding is brittle if ISA assumptions/toolchain behavior shifts.
- **Study notes**:
  - Two major execution bodies: PA-RISC 2.0 fast path and PA-RISC 1.1 fallback (`L$parisc11`).
  - End of file contains portability layer translating unsupported mnemonics into raw opcodes.

---

## `sources/security/openssl/crypto/bn/asm/ppc-mont.pl`

- **Purpose**: Generates PPC Montgomery arithmetic assembly: base `bn_mul_mont_int`, plus newer unrolled `bn_mul4x_mont_int` and `__bn_sqr8x_mont`.
- **Important symbols/config**:
  - Flavor switch (`32`/`64`) sets instruction mnemonics (`lwz/ld`, `mullw/mulld`, etc.), `$SIZE_T`, `$RZONE`.
  - Emits:
    - `.bn_mul_mont_int`
    - `.bn_mul4x_mont_int`
    - `__bn_sqr8x_mont` (entered via equality/length checks)
  - Fast-path gating: divisibility checks (`num` multiple of 4/8) and `ap == bp` for square path.
- **Dependencies**:
  - Perl + `ppc-xlate.pl` translator.
- **Integration role**: High-performance Montgomery multiply/square backend for PPC BN operations, especially private-key workloads.
- **Risks**:
  - Heavy unrolling and modulo-scheduled carry chains are difficult to verify/maintain.
  - Fast paths require strict length conditions; behavior/perf varies by CPU generation.
- **Study notes**:
  - Clear split between legacy loop-based core and newer 4x/8x specialized kernels.
  - Includes stack wiping/conditional copy logic to complete Montgomery reduction securely.

---

## `sources/security/openssl/crypto/bn/asm/ppc.pl`

- **Purpose**: Older PPC asm generator/wrapper for core BN primitives (Comba mul/sqr, add/sub/div words, mul_words variants), ABI-neutral leaf-style focus.
- **Important symbols/config**:
  - Flavor-controlled instruction aliases for 32/64-bit (`$UMULL/$UMULH/$CNTLZ/...`).
  - Emits static assembly blob (`$data`) with symbols like:
    - `.bn_sqr_comba4/.8`
    - `.bn_mul_comba4/.8`
    - `.bn_add_words`, `.bn_sub_words`, `.bn_div_words`, `.bn_mul_words`, `.bn_mul_add_words`, etc.
- **Dependencies**:
  - Perl + `ppc-xlate.pl`.
- **Integration role**: Baseline PPC BN arithmetic backend used where newer mont-specific kernels are not selected.
- **Risks**:
  - Large monolithic inline asm text is hard to evolve safely.
  - Historical ABI/name-decoration notes indicate portability sensitivity across toolchains.
- **Study notes**:
  - This file is mostly a portability preprocessor around preserved hand-written assembly text.
  - Useful as a reference for canonical PPC carry/borrow idioms (`adde/addze/subfe` sequences).

---

## `sources/security/openssl/crypto/bn/asm/ppc64-mont-fixed.pl`

- **Purpose**: Generator for **fixed-size** unrolled Montgomery multiplication on PPC64, currently hard-targeted to `n=6` limbs (ECC P-384 use case).
- **Important symbols/config**:
  - Enforces 64-bit flavor only.
  - OO generator structure:
    - `Mont` base orchestration
    - `Mont::GPR` (mul/mulhu sequence)
    - `Mont::GPR_300` (ISA 3.0 fused `maddld/maddhdu`)
  - Emits:
    - `bn_mul_mont_fixed_n6`
    - `bn_mul_mont_300_fixed_n6`
- **Dependencies**:
  - Perl strict/warnings + `ppc-xlate.pl`.
- **Integration role**: Specialized fixed-length mont kernel for P-384 acceleration, complementing generic PPC mont code.
- **Risks**:
  - Hardcoded limb count limits reuse.
  - Generator indirection raises review burden; subtle arithmetic changes can affect correctness.
- **Study notes**:
  - Class methods cleanly map arithmetic primitives (`mul`, `mul_add`, `mul_last`) to emitted instruction sequences.
  - Includes final subtract-or-copy reduction logic in generated function body.

---

## `sources/security/openssl/crypto/bn/asm/ppc64-mont.pl`

- **Purpose**: Generates FPU-assisted Montgomery multiplication (`bn_mul_mont_fpu64`) for PPC64, with 32-bit adaptation path.
- **Important symbols/config**:
  - Flavor controls `$SIZE_T` and stack/ABI details; endianness tracked via `$LITTLE_ENDIAN`.
  - Entry guards reject unsupported sizes/shape (`num` minimum and evenness checks), returning “not handled”.
  - Uses mixed integer/FPU pipeline with 16-bit decomposition and `fmadd`-heavy accumulation.
- **Dependencies**:
  - Perl + `ppc-xlate.pl`.
- **Integration role**: Alternative PPC mont backend selected for favorable CPUs/build modes; historically tuned against Power6/970 behavior.
- **Risks**:
  - Extremely intricate mixed-domain carry propagation and data shuffling.
  - Multiple architecture/build-specific branches increase regression risk.
- **Study notes**:
  - File comments document historical performance tradeoffs and prior signal-handling constraints in 32-bit contexts.
  - Inner loops are software-pipelined and unrolled around temporary buffers (`tp`, `nap_d`).

---

## `sources/security/openssl/crypto/bn/asm/riscv64-mont.pl`

- **Purpose**: RISC-V64 BN mont generator (2025), emitting `bn_mul_mont` plus `bn_sqr8x_mont` optimized square path.
- **Important symbols/config**:
  - Uses strict/warnings and local `riscv` perlasm module.
  - Register management helpers: `use_reg/use_regs`, `save_regs/load_regs`, with callee-saved tracking.
  - Branching:
    - `bn_mul_mont` routes to square routine when `num % 8 == 0` and `ap == bp`.
  - Contains many helper pseudo-ops (`adds/adcs/adc/subs/sbcs/extr/csel`) to emulate carry/borrow semantics explicitly on RV64.
- **Dependencies**:
  - Perl, `FindBin`, local `riscv.pm` perlasm support.
- **Integration role**: New RV64 assembly backend for OpenSSL BN Montgomery multiply/square.
- **Risks**:
  - Very high algorithmic and state complexity; heavy register reuse and manual stack slot protocol.
  - Correctness depends on careful carry emulation sequences, not native flag-based ops.
- **Study notes**:
  - The square path is a substantial adapted kernel with staged zeroing, cross-term generation, doubling, reduction, and conditional copy.
  - Good candidate for focused differential testing against C reference per limb width/edge sizes.

---

## `sources/security/openssl/crypto/bn/asm/rsaz-2k-avx512.pl`

- **Purpose**: x86_64 generator for AVX512-IFMA RSAZ 2K primitives (52-bit radix Montgomery kernels and table extraction), with toolchain capability gating.
- **Important symbols/config**:
  - Detects assembler/compiler AVX512IFMA support (`$avx512ifma`) via GAS/NASM/Clang heuristics.
  - Emits when supported:
    - `ossl_rsaz_avx512ifma_eligible`
    - `ossl_rsaz_amm52x20_x1_ifma256`
    - `ossl_rsaz_amm52x20_x2_ifma256`
    - `ossl_extract_multiplier_2x20_win5`
  - Fallback path emits `eligible=0` and `ud2` stubs for unsupported toolchains.
  - Includes Win64 SEH unwind metadata/handler emission.
- **Dependencies**:
  - Perl + `x86_64-xlate.pl`; assembler version behavior is a build-time dependency.
- **Integration role**: High-performance RSAZ backend for AVX512IFMA-capable CPUs; dual-lane AMM supports parallel exponentiation workflows.
- **Risks**:
  - Build-detection heuristics may misclassify edge toolchains.
  - Unsupported-toolchain stubs intentionally trap (`ud2`) if wrongly dispatched.
- **Study notes**:
  - Core arithmetic is “Almost Montgomery Multiplication” in radix `2^52` using IFMA on YMM registers.
  - `ossl_extract_multiplier_2x20_win5` is constant-time table extraction via mask/blend, relevant for side-channel review.

