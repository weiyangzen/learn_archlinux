# Research: sources/desktop/qtbase/tests/auto/widgets/widgets/qdatetimeedit/tst_qdatetimeedit.cpp

Source group: `group-016799-bd33e395af58`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/desktop/qtbase/tests/auto/widgets/widgets/qdatetimeedit/.gitignore`
- **Purpose**: Ignores the built test binary `tst_qdatetimeedit` in this test directory.
- **Important symbols/configuration**: Single ignore entry: `tst_qdatetimeedit`.
- **Dependencies**: None.
- **Integration role**: Keeps build artifacts out of source control for this specific auto-test target.
- **Risks**: Minimal; if build output name changes, ignore rule may become stale.
- **Study notes**: Confirms this folder is intended to build a standalone test executable with that exact name.

## FILE: `sources/desktop/qtbase/tests/auto/widgets/widgets/qdatetimeedit/CMakeLists.txt`
- **Purpose**: Defines the `tst_qdatetimeedit` Qt auto-test target.
- **Important symbols/configuration**:
  - Standalone-test bootstrap guard:
    - `if(NOT QT_BUILD_STANDALONE_TESTS AND NOT QT_BUILDING_QT)` then `find_package(Qt6BuildInternals ... STANDALONE_TEST)`.
  - Test target creation via `qt_internal_add_test(tst_qdatetimeedit ...)`.
  - Sources: `tst_qdatetimeedit.cpp`.
  - Linked libs: `Qt::CorePrivate`, `Qt::Gui`, `Qt::Widgets`, `Qt::WidgetsPrivate`.
- **Dependencies**: Public Qt widgets/gui plus private Qt internals (`CorePrivate`, `WidgetsPrivate`), indicating deep behavior verification.
- **Integration role**: Hooks this test into Qt’s internal test infrastructure and CI.
- **Risks**: Use of private libs increases sensitivity to internal API churn.
- **Study notes**: The standalone bootstrap pattern is standard in Qt tests; private linkage is a signal this suite validates internals, not just public API.

## FILE: `sources/desktop/qtbase/tests/auto/widgets/widgets/qdatetimeedit/tst_qdatetimeedit.cpp`
- **Purpose**: Large regression and behavior suite for `QDateTimeEdit`, `QDateEdit`, and `QTimeEdit`, covering parsing, stepping, selection, locale/time-zone handling, calendar popup behavior, and edge-case editing interactions.
- **Important symbols/configuration**:
  - Test class: `tst_QDateTimeEdit` with extensive `private slots` test cases.
  - Helper test widgets/styles:
    - `EditorDateEdit` exposes protected `lineEdit()`.
    - `PressAndHoldStyle` controls auto-repeat hints.
    - `StepModifierStyle` controls `SH_SpinBox_StepModifier`.
  - Helper functions: `modifierToName`, `sectionToName`, `stepDate`, `stepTime`.
  - Lifecycle setup:
    - `initTestCase/init/cleanup/cleanupTestCase` enforce locale defaults, reset widget state, and normalize environment.
  - Conditional coverage:
    - Platform branches (`Q_OS_MACOS`, `Q_OS_WIN`).
    - Feature guards (`QT_CONFIG(wheelevent)`, `QT_CONFIG(timezone)`).
    - Internal/deprecated guards (`QT_BUILD_INTERNAL`, `QT_DEPRECATED_SINCE(6, 10)`).
  - Known-issue handling:
    - `QEXPECT_FAIL(...)` for documented unresolved behavior (e.g., `QTBUG-23674`, `QTBUG-65` paths).
- **Dependencies**:
  - Heavy on Qt Test APIs: `QTest`, data-driven tests (`_data`), `QSignalSpy`, event simulation.
  - Depends on Qt private headers: `private/qdatetimeedit_p.h`, `QtWidgets/private/qapplication_p.h`.
  - Uses locale/time-zone/calendar APIs (`QLocale`, `QTimeZone`, `QCalendarWidget`).
- **Integration role**:
  - Serves as a high-scope regression net for input semantics and platform behavior of date/time editors.
  - Encodes historical bug fixes (`task*`, `QTBUG_*`) to prevent behavioral regressions.
  - Validates both keyboard/mouse UX and signal emission contracts.
- **Risks**:
  - High flakiness potential from locale, timezone, DST transitions, and platform-specific key behavior.
  - Monolithic file size increases maintenance cost and review difficulty.
  - Private API usage can break when internals refactor.
  - Many behavior assertions intentionally lock in legacy quirks, which may hinder cleanup/refactor.
- **Study notes**:
  - Read by test family: constructors/ranges, section navigation, keyboard editing, wrapping, signals, locale/timezone/DST, popup/calendar integration.
  - `*_data` + test-function pairs define expected matrix coverage; start there to understand behavior contracts.
  - `QEXPECT_FAIL` markers distinguish known debt from true regressions.
  - Internal-only section (`dateEditCorrectSectionSize`) is key for parser/display synchronization bugs.

