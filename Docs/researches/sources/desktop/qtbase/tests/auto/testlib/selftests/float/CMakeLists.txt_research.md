# Research: sources/desktop/qtbase/tests/auto/testlib/selftests/float/CMakeLists.txt

Source group: `group-016525-a4e2fc0c0146`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/desktop/qtbase/tests/auto/testlib/selftests/float/CMakeLists.txt`
- **Purpose**: Declares the `float` selftest executable for Qt TestLib floating-point comparison behavior.
- **Important symbols/config**
  - `qt_internal_add_executable(float ...)`
  - `NO_INSTALL`: test-only target, not installed.
  - `EXCEPTIONS`: ensures exception support for this test binary.
  - `OUTPUT_DIRECTORY ${CMAKE_CURRENT_BINARY_DIR}`
  - `SOURCES tst_float.cpp`
  - `LIBRARIES Qt::Test Qt::TestPrivate`
  - `qt_internal_apply_testlib_coverage_options(float)`: applies Qt-internal coverage instrumentation/options.
- **Dependencies**: Qt build internals/macros, public `Qt::Test`, private `Qt::TestPrivate`.
- **Integration role**: Wires this selftest into the QtBase test build pipeline as an internal TestLib validation target.
- **Risks**
  - Uses private testlib (`Qt::TestPrivate`), so behavior/API may change across internal refactors.
  - Internal macro usage ties it to Qt’s in-tree build system (not a standalone CMake pattern).
- **Study notes**: This file is thin; most logic/risk is in `tst_float.cpp`.

### `sources/desktop/qtbase/tests/auto/testlib/selftests/float/tst_float.cpp`
- **Purpose**: Self-validates `QCOMPARE` behavior for `double`, `float`, `qfloat16`, especially fuzzy equality and non-finite handling (NaN, signaling NaN, infinities, signed zero).
- **Important symbols/config**
  - `class tst_float : public QObject` with slots:
    - `doubleComparisons/_data`
    - `floatComparisons/_data`
    - `float16Comparisons/_data`
    - `compareFloatTests/_data`
    - `compareQListDouble`
  - `template <typename F> negate(F)`: bit-level sign flip to avoid optimizer/fast-math surprises.
  - `template <typename F> makeNan(...)`: constructs NaN payloads/signaling-vs-quiet variants.
  - `nonFinite_data(F zero, F one)`: shared row generator for NaN/SNaN/inf edge cases.
  - `tst_float::tst_float()`: `feholdexcept(&env)` to preserve FP exception state during tests.
  - `QTEST_MAIN(tst_float)`.
- **Dependencies**
  - QtCore: `QCoreApplication`, `qfloat16`, integer traits/helpers.
  - QtTest: `QTest`, `QCOMPARE`, data-driven row APIs.
  - C FP env: `<fenv.h>`.
  - Private include: `QtTest/private/qemulationdetector_p.h` (not visibly used in this snippet).
- **Integration role**: Regression guard for TestLib comparison semantics, including explicit expected pass/fail scenarios that encode fuzzy-threshold policy.
- **Risks**
  - **Intentional failures** are part of selftest design; running this as a normal unit test without harness expectations can appear “broken.”
  - Floating-point boundary rows are explicitly noted as somewhat unreliable near limits (rounding/platform variance).
  - FP env and signaling-NaN behavior may vary by compiler/architecture/libc settings.
  - Private header dependency can be brittle.
- **Study notes**
  - Encoded fuzzy rules to remember:
    - `double`: relative tolerance around `1e-12`, plus null-zone behavior.
    - `float`: relative tolerance around `1e-5`, plus null-zone behavior.
    - `qfloat16`: much coarser tolerance (commented as ~1 part in 102.5).
  - Non-finite comparisons are deliberately special-cased: many NaN-vs-NaN forms are expected to pass in `QCOMPARE` semantics here.
  - `compareQListDouble()` checks container-level compare output path, not just scalar overloads.

