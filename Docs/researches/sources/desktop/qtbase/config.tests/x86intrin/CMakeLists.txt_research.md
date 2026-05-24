# Research: sources/desktop/qtbase/config.tests/x86intrin/CMakeLists.txt

Source group: `group-013384-3e4ecd39271f`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE: `sources/desktop/qtbase/config.tests/x86intrin/CMakeLists.txt`

**Purpose**
- Defines a Qt configure-time compile test target (`x86intrin`) to verify compiler support for a specific set of x86 intrinsic-related ISA flags.

**Important symbols / configuration**
- `cmake_minimum_required(VERSION 3.16)`
- `project(x86intrin LANGUAGES CXX)`
- `add_executable(x86intrin main.cpp)`
- Compiler-conditional flags:
  - Clang/GNU/IntelLLVM/QCC: `-march=cannonlake -mrdrnd -mrdseed -maes -msha -w`
  - MSVC: `-arch:AVX512 -W0`

**Dependencies**
- CMake.
- A C++ compiler matching one of the tested IDs.
- Toolchain support for the selected architecture/extensions and intrinsics headers used by `main.cpp`.

**Integration role**
- Part of QtBase `config.tests`: likely used by the configure/probe pipeline to decide whether advanced x86 intrinsics can be compiled with the active toolchain.

**Risks / caveats**
- Hardcoding `-march=cannonlake` and AVX512-oriented switches can fail on older compilers even if some intrinsics are available.
- `-w` / `-W0` suppresses warnings, which may hide useful diagnostics during failures.
- Compiler-ID branching may miss other compatible compilers.

**Study notes**
- This file is about *compile capability probing*, not runtime CPU detection.
- The selected flags intentionally bias toward a high baseline (Cannon Lake/AVX512-era feature set).

---

### FILE: `sources/desktop/qtbase/config.tests/x86intrin/main.cpp`

**Purpose**
- Exercises a broad set of x86/x86_64 intrinsics from multiple ISA generations to confirm headers, builtins, and codegen support in the compiler.

**Important symbols / configuration**
- Includes `<immintrin.h>`.
- Core probe function: `int test(int argc, char **argv)`.
- Uses intrinsics across feature families:
  - RNG/security: `_rdrand32_step`, `_rdseed32_step` (guarded for QNX)
  - Bit-manip: `_blsmsk_u32`, `_lzcnt_u32`, `_tzcnt_u32`, `_bzhi_u32`
  - SIMD/FP: `_mm256_fmadd_pd`, `_mm256_cvtpd_ps`, `_mm_cvtps_ph`
  - Crypto/hash: `_mm_aesenc_si128`, SHA intrinsics
  - AVX-512 variants: mask loads, broadcast, IFMA, VBMI
- QNX-specific conditional:
  - `#ifndef __QNXNTO__` around `_rdseed32_step` due to known compiler intrinsic gap.

**Dependencies**
- Compiler intrinsic definitions in `<immintrin.h>`.
- Matching compile flags from CMake test to enable required instruction sets.
- ABI/type support for `__m128*`, `__m256*`, `__m512*` vector types.

**Integration role**
- Serves as the actual compile target body for the configure test: if this compiles, Qt can infer strong x86 intrinsic/toolchain capability.

**Risks / caveats**
- No runtime CPUID checks; executing on unsupported CPUs would be unsafe, but config tests are usually compile-focused.
- Intrinsic availability is compiler-version-sensitive (commented minimums indicate expected floor).
- Some loads use `argv`/`argv[0]` with vector mask operations; correctness is irrelevant for probe semantics but could be fragile if executed broadly.

**Study notes**
- The return value (`_mm256_extract_epi32(data3, 0)`) ensures generated values are used, discouraging aggressive dead-code elimination.
- Comments map each intrinsic to ISA/microarchitecture lineage, useful for understanding why `cannonlake`-class flags are chosen.

