# Research: sources/desktop/qtbase/config.tests/x86_simd/CMakeLists.txt

Source group: `group-013383-6bb003581bce`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/desktop/qtbase/config.tests/x86_simd/CMakeLists.txt`

### Purpose
Builds a tiny configure-time SIMD probe executable (`SimdTest${SIMD}`) to verify whether a requested x86 SIMD feature can be compiled with the expected flags/defines.

### Important symbols / configuration
- `SIMD`: input feature name (e.g., `VAES`, `AVX512VBMI2`), converted to uppercase as `upper_simd`.
- `QT_CFLAGS_${upper_simd}`: expected compiler flags for that SIMD feature (must come from included Qt CMake support files).
- `QT_COMPILER_SUPPORTS_${upper_simd}`: preprocessor define injected into the test source.
- Includes:
  - `QtPlatformSupport.cmake`
  - `QtCompilerOptimization.cmake`

### Dependencies
- CMake `3.16+`.
- Qt internal CMake modules above, which are expected to define SIMD flag mappings.
- `main.cpp` in same test directory.

### Integration role
- Used as a configure/`try_compile()` test project in QtBase configuration.
- If SIMD flag mapping is missing, it intentionally forces compile failure by setting invalid flag `--qt-cflags-not-found` (avoids CMake `error()` because that would interfere with `try_compile` behavior).

### Risks / limitations
- Explicit TODOs:
  - Only handles one SIMD entry at a time.
  - Does not append/merge flags like qmake path.
- Reliance on dynamic variable name (`QT_CFLAGS_*`) makes missing config easy to misdiagnose without tracing module setup.
- Forced-error strategy gives clear failure but not rich diagnostics.

### Study notes
- Key flow: `SIMD` input → uppercase → fetch Qt flags → define compile macro → build tiny executable.
- This is compile-capability detection, not runtime CPU-feature detection.

---

## FILE: `sources/desktop/qtbase/config.tests/x86_simd/main.cpp`

### Purpose
Implements compile-only SIMD intrinsic checks gated by `QT_COMPILER_SUPPORTS_*` macros to validate compiler support for specific x86 instruction sets.

### Important symbols / configuration
- `#include <immintrin.h>`: central intrinsic header.
- `T(x)` macro → `QT_COMPILER_SUPPORTS_##x`.
- `attribute_target(x)`:
  - GCC/Clang-style `__attribute__((__target__(...)))` when applicable.
  - Empty on Intel compiler/MSVC or when `NO_ATTRIBUTE` is set.
- Feature test functions:
  - `test_avx512vbmi2()` for `AVX512VBMI2`, target string `"avx512vl,avx512vbmi2"`.
  - `test_vaes()` for `VAES`, target string `"avx2,vaes"`.

### Dependencies
- Macros defined from CMake (`QT_COMPILER_SUPPORTS_AVX512VBMI2`, `..._VAES`).
- Compiler intrinsic support for used instructions/types (`__m128i`, `__m256i`, related intrinsics).

### Integration role
- Source side of the configure probe executable.
- If macros are set and intrinsics/targets are unsupported, compile fails, signaling feature unavailability in configure phase.
- `main()` returns `0`; functionality is intentionally just “can compile”.

### Risks / limitations
- No runtime execution/CPU detection; purely compile-time validation.
- Assumes `<immintrin.h>` availability on “supported compilers”.
- Target attributes are compiler-specific; behavior differs on MSVC/Intel path (attribute disabled).
- Intrinsics used in test bodies can become brittle across compiler versions/toolchains.

### Study notes
- This file is intentionally minimal: it validates frontend/intrinsic acceptance, not correctness/performance.
- Macro gating + target attributes is the core mechanism tying configure flags to source-level SIMD feature checks.

