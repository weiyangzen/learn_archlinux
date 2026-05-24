# Research: sources/desktop/qtbase/tests/auto/widgets/kernel/qsizepolicy/tst_qsizepolicy.cpp

Source group: `group-016766-7d65a3bebc99`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE: `sources/desktop/qtbase/tests/auto/widgets/kernel/qsizepolicy/CMakeLists.txt`

- **Purpose:** Defines and registers the `tst_qsizepolicy` Qt auto-test target.
- **Key configuration/symbols:**
  - Standalone bootstrap guard:
    - `if(NOT QT_BUILD_STANDALONE_TESTS AND NOT QT_BUILDING_QT)` sets `cmake_minimum_required(3.16)`, `project(...)`, and `find_package(Qt6BuildInternals ... STANDALONE_TEST)`.
  - Test target:
    - `qt_internal_add_test(tst_qsizepolicy ...)`
    - Source: `tst_qsizepolicy.cpp`
    - Linked libs: `Qt::Gui`, `Qt::Widgets`, `Qt::WidgetsPrivate`
- **Dependencies:** Qt test infra + Widgets internals (`Qt::WidgetsPrivate` indicates testing behavior not purely public API surface).
- **Integration role:** Hooks this test into QtBase’s CMake-driven test suite in both in-tree and standalone test modes.
- **Risks/notes:**
  - Reliance on `Qt::WidgetsPrivate` can make test expectations sensitive to internal refactors.
  - Dual-mode build logic is useful but can hide environment-specific failures (standalone vs full Qt build).


### FILE: `sources/desktop/qtbase/tests/auto/widgets/kernel/qsizepolicy/tst_qsizepolicy.cpp`

- **Purpose:** Verifies `QSizePolicy` semantics: enum stringification, constexpr support, defaults, setters/getters, transpose behavior, serialization format, clamp behavior for stretch values, and hash consistency.
- **Important symbols and test structure:**
  - `Q_DECLARE_METATYPE(...)` for `Qt::Orientations`, `QSizePolicy::Policy`, `QSizePolicy::ControlType`.
  - Test class `tst_QSizePolicy` with slots:
    - `qtest`, `constExpr`, `defaultValues`, `getSetCheck`, `transposed`, `dataStream`, `horizontalStretch`, `verticalStretch`, `qhash`.
  - Shared data generator `data()` + `makeRow(...)` builds table-driven permutations.
  - `PrettyPrint` helper wraps `QTest::toString` output for enum/flag name validation.
  - `cleanup()` ensures no leaked top-level widgets between tests.
- **Dependencies:**
  - Qt Test (`QTest`, `QCOMPARE`, `QFETCH`, `QTEST_MAIN`)
  - Qt Widgets types (`QSizePolicy`, `QApplication`, `QPixmap`)
  - Qt I/O (`QDataStream`, `QByteArray`, optional `QFile` under `GENERATE_BASELINE`)
  - Compiler feature macros (`Q_CC_GNU`, `QT_HAS_CONSTEXPR_BITOPS`)
- **Integration role:** Regression suite for a core widget-layout type whose behavior affects layout sizing, expansion, and binary stream compatibility.
- **Risks and edge observations:**
  - `data()` intentionally limits `policies` to `Fixed/Minimum/Ignored`; comment + `FIXME` notes `expandingDirections()` never exercises `ExpandFlag` paths here.
  - `hfw`/`wfh` combination excludes both true at once (`j < 3`), so that state is untested.
  - `dataStream()` asserts exact packed-byte layout; valuable for compatibility, but brittle if internal bit packing/enums evolve.
  - `constExpr()` is compiler-gated and may skip on older GNU toolchains, reducing coverage in those environments.
  - A duplicated `verticalStretch` default check exists (harmless redundancy).
- **Study notes:**
  - This file is both API-behavior and ABI/serialization guardrail.
  - If extending coverage, prioritize `ExpandFlag` policies (`Expanding`, `MinimumExpanding`) and additional hfw/wfh state combinations.
  - `qhash()` explicitly checks value-equivalent construction paths produce equal hashes, helping container-key stability.

