# Research: sources/desktop/qtbase/config.tests/armintrin/CMakeLists.txt

Source group: `group-013374-9c3ba150eb1d`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/desktop/qtbase/config.tests/armintrin/CMakeLists.txt`

### Purpose
Builds a tiny SIMD probe executable (`SimdTest${SIMD}`) for Qt configure-time detection of ARM intrinsic support (e.g., Crypto, SVE) via `try_compile`-style tests.

### Important symbols / configuration
- `SIMD` (input variable): selects which SIMD capability is being tested.
- `upper_simd`: uppercase transform of `SIMD`, used to form variable/macro names.
- `QT_CFLAGS_ARM_${upper_simd}`: expected compile flags for that ARM feature.
- `QT_COMPILER_SUPPORTS_${upper_simd}`: compile definition injected into C++ test source.
- Includes:
  - `../../cmake/QtPlatformSupport.cmake`
  - `../../cmake/QtCompilerOptimization.cmake`

### Dependencies
- CMake >= 3.16
- Qt internal CMake modules above
- Compiler/toolchain that accepts ARM feature flags from `QT_CFLAGS_ARM_*`

### Integration role
Part of Qt’s `config.tests` pipeline: if this target compiles, configure can mark a specific ARM intrinsic capability as available.

### Risks / observations
- In the fallback branch, it sets `QT_CFLAGS_${upper_simd}` to `--qt-cflags-not-found`, but compile options consume `QT_CFLAGS_ARM_${upper_simd}`.  
  This name mismatch may prevent the intended forced compile failure when flags are missing.
- Correct behavior depends on `SIMD` being set to values that match pre-defined Qt flag variables.

### Study notes
Track where `SIMD` and `QT_CFLAGS_ARM_*` are populated in Qt’s top-level configure logic; that determines whether this test is reliable or can false-pass.

---

## `sources/desktop/qtbase/config.tests/armintrin/main.cpp`

### Purpose
Provides architecture-intrinsic compile probes gated by feature macros; runtime behavior is irrelevant (`main` returns 0).

### Important symbols / configuration
- `QT_COMPILER_SUPPORTS_CRYPTO` branch:
  - Includes `<arm_neon.h>`
  - Defines `aeshash(...)` using ARM AES intrinsics:
    - `vaeseq_u8`, `vaesmcq_u8`, `veorq_u8`
- `QT_COMPILER_SUPPORTS_SVE` branch:
  - Includes `<arm_sve.h>`
  - Defines `qt_memfill64_sve(...)` using SVE intrinsics:
    - `svdup_n_u64`, `svwhilelt_b64_s64`, `svst1_u64`, `svcntd`, `svptest_any`, `svptrue_b64`
- `main(...)` is a stub for linkable executable.

### Dependencies
- ARM intrinsic headers and compiler support for selected extension.
- Compile definition from CMake (`QT_COMPILER_SUPPORTS_${upper_simd}`) to select branch.

### Integration role
Acts as the source body compiled by the CMake test target; successful compilation implies compiler+flags support those instructions.

### Risks
- If no expected macro is defined, intrinsic code is skipped and file still compiles, so correctness depends on CMake passing the right definition.
- Intrinsic API availability is compiler/version dependent; wrong flags or old toolchain produce failures (intended for detection).

### Study notes
This is a compile-capability test, not a functional test. Focus on macro plumbing from CMake and toolchain flags rather than algorithm semantics.

