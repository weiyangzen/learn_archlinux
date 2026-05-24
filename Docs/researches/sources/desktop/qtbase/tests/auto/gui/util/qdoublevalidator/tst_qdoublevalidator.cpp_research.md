# Research: sources/desktop/qtbase/tests/auto/gui/util/qdoublevalidator/tst_qdoublevalidator.cpp

Source group: `group-016311-8328e6eb0aad`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/desktop/qtbase/tests/auto/gui/util/qdoublevalidator/.gitignore`
- **Purpose**: Ignores the generated test executable `tst_qdoublevalidator` when builds happen in or near source tree.
- **Important symbols/config**: Single ignore entry: `tst_qdoublevalidator`.
- **Dependencies**: None (Git ignore behavior only).
- **Integration role**: Keeps repo clean during local/CI test runs.
- **Risks**: If build artifact names change, stale binaries may stop being ignored.
- **Study notes**: Confirms expected test target name used by CMake/autotest setup.

## FILE: `sources/desktop/qtbase/tests/auto/gui/util/qdoublevalidator/CMakeLists.txt`
- **Purpose**: Defines the Qt autotest target for `QDoubleValidator`.
- **Important symbols/config**:
  - Standalone guard: `if(NOT QT_BUILD_STANDALONE_TESTS AND NOT QT_BUILDING_QT)`.
  - Bootstraps standalone test project with `Qt6BuildInternals` + `STANDALONE_TEST`.
  - `qt_internal_add_test(tst_qdoublevalidator ...)` with source `tst_qdoublevalidator.cpp`.
  - Links `Qt::Gui` (where `QDoubleValidator` lives).
- **Dependencies**: CMake (>=3.16 in standalone mode), Qt build internals, Qt Gui module.
- **Integration role**: Registers this test into Qt’s internal test suite and standalone test workflows.
- **Risks**: Uses Qt internal CMake API (`qt_internal_add_test`), so external reuse is limited.
- **Study notes**: Minimal target wiring; behavior is all in the C++ test file.

## FILE: `sources/desktop/qtbase/tests/auto/gui/util/qdoublevalidator/tst_qdoublevalidator.cpp`
- **Purpose**: Comprehensive behavioral test suite for `QDoubleValidator` across locales, notation modes, range/precision rules, fixup normalization, and signal emissions.
- **Important symbols/config**:
  - Test class: `tst_QDoubleValidator` (`Q_OBJECT`, QtTest private slots pattern).
  - State aliases: `INV`, `ITM`, `ACC` for `QValidator::State`.
  - Core test groups:
    - `validate_data()/validate()`: massive table-driven matrix for ranges, decimals, scientific vs standard notation, locale differences, malformed input, edge values (`inf`, `nan`, Arabic digits).
    - `validateThouSep_*`: grouping separator behavior and `QLocale::RejectGroupSeparator`.
    - `zeroPaddedExponent_*`: `QLocale::RejectLeadingZeroInExponent`.
    - `validateIntEquiv_*`: decimals=0 semantics (integer-like acceptance/intermediate/invalid transitions).
    - `notifySignals()`: verifies `topChanged`, `bottomChanged`, `decimalsChanged`, `notationChanged`, and `changed` emission counts.
    - `fixup_data()/fixup()`: canonicalization/output formatting across `C`, `en`, `de`, `es`, `hi`.
    - `setRangeOverloads_*`: verifies `setRange(min,max)` vs `setRange(min,max,decimals)` effects.
  - Locale handling safety: repeated use of `qScopeGuard` to restore global default locale.
  - Entry point: `QTEST_APPLESS_MAIN(tst_QDoubleValidator)`.
- **Dependencies**:
  - Qt Test framework (`QTest`, data-driven rows, `QCOMPARE`).
  - `QSignalSpy` for signal assertions.
  - `QDoubleValidator`, `QLocale`, `QValidator`.
- **Integration role**: Regression net for validator parsing/formatting rules that affect GUI input validation and locale-sensitive numeric UX throughout Qt apps.
- **Risks**:
  - Locale-rule expectations can be sensitive to locale data/runtime changes.
  - Large manual data tables are high-maintenance and easy to drift when behavior intentionally changes.
  - `qScopeGuard` appears via transitive includes here; include fragility is possible if headers change.
- **Study notes**:
  - Strong example of Qt table-driven testing style.
  - Distinguishes `Intermediate` from `Invalid` carefully for editable text workflows.
  - `fixup()` tests are especially useful for understanding canonical output contracts beyond mere `validate()` acceptance.

