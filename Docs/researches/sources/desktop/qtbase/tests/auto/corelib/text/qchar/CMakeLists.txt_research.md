# Research: sources/desktop/qtbase/tests/auto/corelib/text/qchar/CMakeLists.txt

Source group: `group-015972-7d1a264e9fc0`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/desktop/qtbase/tests/auto/corelib/text/qchar/.gitignore`
- **Purpose**: Ignores the built test executable `tst_qchar` in this test directory.
- **Important symbols/config**: Single ignore entry `tst_qchar`.
- **Dependencies**: Depends on local build output naming convention.
- **Integration role**: Keeps Qt test build artifacts out of source control for this unit-test module.
- **Risks**: Only covers one binary name; additional variant outputs may still appear as untracked files depending on generator/platform.
- **Study notes**: Compare with CMake target names (`tst_qchar_restricted_ascii`, `tst_qchar_no_cast_from_ascii`) to understand whether those variants emit differently named artifacts in your build setup.

### `sources/desktop/qtbase/tests/auto/corelib/text/qchar/CMakeLists.txt`
- **Purpose**: Defines build/test wiring for QChar auto-tests, including three compile-configuration variants.
- **Important symbols/configuration**:
  - Standalone test bootstrap guard:
    - `if(NOT QT_BUILD_STANDALONE_TESTS AND NOT QT_BUILDING_QT)` with `find_package(Qt6BuildInternals ... STANDALONE_TEST)`.
  - Shared test data: `data/NormalizationTest.txt`.
  - Targets created in loop via `qt_internal_add_test(...)`:
    - `tst_qchar`
    - `tst_qchar_restricted_ascii`
    - `tst_qchar_no_cast_from_ascii`
  - Variant compile defines:
    - `QT_RESTRICTED_CAST_FROM_ASCII`
    - `QT_NO_CAST_FROM_ASCII`
    - class rename defines (`tst_QChar=...`) to avoid symbol/moc collisions.
- **Dependencies**:
  - Qt internal CMake APIs (`qt_internal_add_test`, `qt_internal_extend_target`).
  - `Qt::CorePrivate`.
  - Normalization test data file at runtime.
- **Integration role**: Ensures the same source file is validated under different ASCII-cast policies, catching API/ABI behavior differences at compile and runtime.
- **Risks**:
  - Internal Qt CMake macros can change across Qt versions.
  - Missing/relocated test data breaks normalization coverage.
  - Variant behavior is compile-flag dependent; external consumers may not mirror these exact flags.
- **Study notes**: The three-target strategy is central: many `static_assert`s in the source are intentionally conditioned by these defines.

### `sources/desktop/qtbase/tests/auto/corelib/text/qchar/tst_qchar.cpp`
- **Purpose**: Comprehensive unit test suite for `QChar` conversion semantics, Unicode properties, casing, normalization, decomposition, and metadata APIs.
- **Important symbols/configuration**:
  - Compile-time conversion policy checks:
    - Templates `implicitly`, `explicitly`, `disabled`.
    - `static_assert`s gated by `QT_NO_CAST_FROM_ASCII`, `QT_RESTRICTED_CAST_FROM_ASCII`, `Q_OS_WIN`, `__cpp_char8_t`.
    - Explicitly documents disabled conversions “from Qt 6.9” (e.g., `bool`, `std::byte`, wide integer/enums).
  - Test class `tst_QChar` with broad `private slots` coverage.
  - Data-driven Qt Test usage:
    - `QTest::addColumn`, `QTest::addRow`, `QFETCH`.
  - Unicode normalization:
    - File-driven conformance (`NormalizationTest.txt`) except on WASM.
    - Manual edge/regression checks (`QTBUG-71894`, normalization corrections).
  - Entry point: `QTEST_APPLESS_MAIN(tst_QChar)`.
- **Dependencies**:
  - Qt Test (`QTest`, QVERIFY/QCOMPARE/QSKIP).
  - Qt Core text/file APIs (`QChar`, `QString`, `QStringView`, `QFile`, `QFINDTESTDATA`).
  - Platform/compiler feature macros (`Q_OS_WIN`, `Q_OS_WASM`, C++23 conditionals).
  - Unicode data embedded in Qt’s character property tables.
- **Integration role**:
  - Guards correctness of `QChar` behavior against Unicode expectations and historical regressions.
  - Validates behavior across build-policy variants wired by CMake.
  - Serves as contract tests for Qt Core text semantics used transitively by higher-level Qt APIs.
- **Risks**:
  - **Unicode-version sensitivity**: hardcoded expected values can break when Qt updates internal Unicode tables.
  - **Platform skew**: Windows-only wchar tests and WASM test omission create coverage asymmetry.
  - **Performance/runtime cost**: loops over all code points (`0..LastValidCodePoint`) may be heavy in constrained CI.
  - **Data-file coupling**: normalization conformance relies on external test data file integrity.
- **Study notes**:
  - Read in layers:
    1. compile-time conversion assertions,
    2. operator/casing/property tests,
    3. normalization/decomposition/regression blocks.
  - Pay attention to overload symmetry checks (`QChar` vs `QLatin1Char`) and to explicit invalid/unassigned code-point expectations, since these often expose subtle regressions.

