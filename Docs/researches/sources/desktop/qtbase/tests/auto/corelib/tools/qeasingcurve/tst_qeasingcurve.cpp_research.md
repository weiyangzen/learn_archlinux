# Research: sources/desktop/qtbase/tests/auto/corelib/tools/qeasingcurve/tst_qeasingcurve.cpp

Source group: `group-016049-c83ea6b3a121`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/desktop/qtbase/tests/auto/corelib/tools/qeasingcurve/CMakeLists.txt`

- **Purpose**: Defines the `tst_qeasingcurve` autotest target for `QEasingCurve` in Qt CoreLib tools.
- **Important configuration**:
  - Conditional standalone setup when not building inside full Qt (`QT_BUILD_STANDALONE_TESTS` and `QT_BUILDING_QT` guards).
  - Requires CMake `3.16` in standalone mode.
  - Uses `find_package(Qt6BuildInternals REQUIRED COMPONENTS STANDALONE_TEST)`.
  - Registers test via `qt_internal_add_test(...)` with source `tst_qeasingcurve.cpp`.
  - Links `Qt::TestPrivate` (internal Qt test helpers/macros).
- **Dependencies**:
  - Qt build internals (for standalone tests).
  - Qt test framework internals (`Qt::TestPrivate`).
- **Integration role**:
  - Build-system glue so this source-level test is compiled and run in Qt CI/local test runs.
- **Risks / maintenance notes**:
  - Reliance on `Qt::TestPrivate` means coupling to internal testing API, not public-stable API.
  - Standalone gating logic can break if build flags/conventions change across Qt build systems.
- **Study notes**:
  - This file is minimal and deterministic; most behavior/risk lives in the C++ test logic.

---

## FILE: `sources/desktop/qtbase/tests/auto/corelib/tools/qeasingcurve/tst_qeasingcurve.cpp`

- **Purpose**: Comprehensive behavioral/regression test suite for `QEasingCurve`, including numeric correctness, edge cases, serialization compatibility, meta-type/property behavior, operators, and move semantics.
- **Important symbols / test areas**:
  - `class tst_QEasingCurve`: main QObject-based test fixture with many `private slots`.
  - `type()` / `propertyDefaults()`: validates default and retained values of `period`, `amplitude`, `overshoot`, and invalid type handling (with expected warnings).
  - `valueForProgress_data()` + `valueForProgress()`: large table-driven baseline for many easing types with error-bound tolerance (`0.00006`), plus endpoint checks.
  - `setCustomType()` + `discreteEase()`: verifies custom easing function path and reset back to built-in type; includes MinGW-specific guard for known precision issue.
  - `operators()` / `comparisonCompiles()`: swap, assignment, equality semantics, including subtle “default vs explicitly assigned” behavior.
  - `tst_QEasingProperties` + `properties()` + `metaTypes()`: QVariant/property-system and metatype registration validation.
  - `propertyOrderIsNotImportant()`: confirms setter order does not alter behavior.
  - `bezierSpline_data()` / `bezierSpline()` and `setupBezierSpline(...)`: spline parsing, setup, and numerical validation (`errorBound = 0.002`) including “nasty/complex” curves.
  - `tcbSpline_data()` / `tcbSpline()` and `setupTCBSpline(...)`: same for TCB spline segments.
  - `_fast_cbrt(float|double)` + `testCbrtFloat()` / `testCbrtDouble()`: validates fast cube-root approximation plus Newton refinement against `std::pow`.
  - `cpp11()`: move ctor/move assignment behavior checks.
  - `quadraticEquation()`: regression coverage for degenerate cubic-solving cases in Bezier solving (linear/quadratic/nearly-degenerate/zero-length segments).
  - `streamInOut_data()` / `streamInOut()`: `QDataStream` versioned serialization compatibility (`Qt_5_11` expected inequality vs `Qt_5_13` expected equality).
  - `QTEST_MAIN(...)`: standard Qt test entry point.
- **Dependencies**:
  - `QTest` framework and `Qt::TestPrivate` macros/helpers.
  - `QEasingCurve` API including spline/custom-function/streaming paths.
  - Qt metaobject/metatype/property system (`QMetaType`, `QVariant`, QObject properties).
  - Core numeric/util APIs (`qAbs`, `qFloor`, `std::pow`).
- **Integration role**:
  - Acts as regression safety net for animation/easing math used widely in Qt UI/animation subsystems.
  - Also guards ABI/behavior expectations for serialization and type-system integration.
- **Risks / weak points**:
  - Heavy dependence on fixed numeric baselines and tolerances; vulnerable to platform/compiler floating-point differences.
  - Intentional compiler/platform conditionals (MinGW) indicate known non-uniform behavior.
  - Large generated tables are hard to audit manually and can hide accidental baseline drift.
  - Inline duplicated math helpers (`_fast_cbrt`) must stay aligned with production implementation intent.
  - Comments note API weakness: parameter defaults persist across type changes, which may surprise users.
- **Study notes**:
  - Treat this file as both spec and regression history for `QEasingCurve`.
  - Key high-value sections for understanding failure modes are `quadraticEquation()`, spline tests, and stream version compatibility.
  - If updating easing internals, reevaluate numeric tolerances and cross-compiler behavior first, then regenerate/validate baseline data carefully.

