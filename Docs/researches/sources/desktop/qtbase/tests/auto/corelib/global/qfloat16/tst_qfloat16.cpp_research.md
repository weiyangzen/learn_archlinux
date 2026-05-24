# Research: sources/desktop/qtbase/tests/auto/corelib/global/qfloat16/tst_qfloat16.cpp

Source group: `group-015079-eb4002d2138a`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/desktop/qtbase/tests/auto/corelib/global/qfloat16/CMakeLists.txt`

- **Purpose:** Defines the `tst_qfloat16` auto-test target for Qt Core `qfloat16`.
- **Build configuration:**
  - Supports both in-tree Qt builds and standalone test builds.
  - Standalone path sets `cmake_minimum_required(3.16)`, creates `project(tst_qfloat16)`, and requires `Qt6BuildInternals` with `STANDALONE_TEST`.
- **Important symbols/config:**
  - `qt_internal_add_test(tst_qfloat16 ...)` with source `tst_qfloat16.cpp`.
  - Links `Qt::TestPrivate` (needed for internal comparison test helpers).
  - If `QT_FEATURE_cxx20_format` is enabled and current standard is `< 20`, target is bumped to `CXX_STANDARD 20` (not strictly required via `CXX_STANDARD_REQUIRED OFF`) to enable `std::format` coverage.
- **Integration role:** Wires the test into Qt’s internal test harness and conditionally upgrades language mode to exercise C++20 formatting support.
- **Risks:**
  - Behavior depends on feature probes (`QT_FEATURE_cxx20_format`) and toolchain standard library readiness.
  - Using `Qt::TestPrivate` ties test to Qt internal APIs.

## FILE: `sources/desktop/qtbase/tests/auto/corelib/global/qfloat16/tst_qfloat16.cpp`

- **Purpose:** Comprehensive behavioral and compile-time validation suite for `qfloat16` (comparisons, arithmetic, conversions, classification, limits, serialization, text I/O, and `std::format` support).
- **Important symbols/tests:**
  - `tst_qfloat16` QObject test class with many `private slots`.
  - `compareCompiles()` + `QTestPrivate::testAllComparisonOperatorsCompile<...>()`: verifies cross-type operator availability.
  - `checkArithmeticCompiles<RHS>()`: constexpr/type-rule checker for unary/binary ops, increment/decrement, and compound assignments.
  - `operatorsAreConstexpr()`: compile-time checks gated by `QFLOAT16_IS_NATIVE`.
  - Data-driven tests: `ordering*`, `fuzzyCompare*`, `fuzzyIsNull*`, `ltgt*`, `arithOps*`, `finite*`, `format*`.
  - Edge-case tests: `qNaN()`, `infinity()`, `limits()`, `mantissaOverflow()`.
  - Bulk conversion checks: `qFloatToFloat16`, `qFloatFromFloat16` (+ optional exhaustive `DO_FULL_TEST` paths).
  - Serialization/I/O contracts: `dataStream()`, `textStream()`.
  - Helper: `powf16()` for exponent-based limits checks.
- **Key compile/runtime gates:**
  - `QFLOAT16_IS_NATIVE`, `QT_SUPPORTS_INT128`, `QT_SUPPORTS_STD_FORMAT`, `QT_CONFIG(signaling_nan)`.
  - `DO_FULL_TEST` disabled by default (very heavy exhaustive coverage omitted).
  - `#pragma GCC optimize "no-fast-math"` + runtime skip for old non-conformant fast-math.
  - Platform skip for VxWorks long-double comparison path (documented linker issue).
- **Dependencies:**
  - Qt test stack: `QTest`, `QTestPrivate` (private header), `QFloat16`, `QMetaType`, `QTextStream`.
  - C/C++ numeric ecosystem: `std::numeric_limits`, FP classify APIs, locale/format machinery for C++20.
  - Assumes 32-bit `float` (`static_assert(sizeof(float) == sizeof(quint32))`).
- **Integration role:** Acts as regression safety net for `qfloat16` semantics across compilers/architectures and across API boundaries (operators, conversion kernels, streams, metatype persistence, standard formatting interop).
- **Risks and fragility:**
  - Locale-sensitive `std::format` tests may vary by host locale availability (`de_DE`/`de-DE` guarded with try/catch).
  - Some checks rely on fuzzy comparison behavior; exactness is selectively asserted with `QCOMPARE_EQ`.
  - Private test helper dependency can break with internal API shifts.
  - Non-native float16 paths get less constexpr coverage due guarded sections.
  - Known exclusions/bugs are documented inline (e.g., QTBUG-118193 comments, VxWorks linker issue).
- **Study notes:**
  - This file is both API-compatibility and language-lawyering coverage (promotion ranks, compile-time validity, and UB avoidance before FP→int conversion).
  - Serialization byte checks in `dataStream()` effectively pin wire representation expectations.
  - `QCOMPARE(nan, nan)` appears intentionally despite IEEE `nan != nan`, reflecting Qt test semantics around `qfloat16` comparison behavior.

