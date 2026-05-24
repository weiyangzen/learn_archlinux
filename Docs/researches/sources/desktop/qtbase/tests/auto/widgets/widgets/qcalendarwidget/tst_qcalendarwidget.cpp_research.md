# Research: sources/desktop/qtbase/tests/auto/widgets/widgets/qcalendarwidget/tst_qcalendarwidget.cpp

Source group: `group-016795-9ba03a852090`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE: `sources/desktop/qtbase/tests/auto/widgets/widgets/qcalendarwidget/.gitignore`

**Purpose**
- Ignores the local test binary `tst_qcalendarwidget` generated in this directory.

**Important symbols/configuration**
- Single ignore entry: `tst_qcalendarwidget`.

**Dependencies**
- Implicitly tied to the test target name defined in CMake (`tst_qcalendarwidget`).

**Integration role**
- Keeps build artifacts out of source control for this specific autotest folder.

**Risks**
- If target name changes, ignore rule can go stale and new binary may appear as untracked.
- Covers only this filename; platform-specific suffixes/paths are handled elsewhere (or not needed in this tree layout).

**Study notes**
- Confirms this directory is intended to be built in-place in some workflows (hence per-test ignore).

---

### FILE: `sources/desktop/qtbase/tests/auto/widgets/widgets/qcalendarwidget/CMakeLists.txt`

**Purpose**
- Defines and registers the `tst_qcalendarwidget` Qt autotest.

**Important symbols/configuration**
- Conditional standalone bootstrap:
  - If not in full Qt build (`NOT QT_BUILD_STANDALONE_TESTS AND NOT QT_BUILDING_QT`), it sets:
    - `cmake_minimum_required(VERSION 3.16)`
    - `project(tst_qcalendarwidget LANGUAGES CXX)`
    - `find_package(Qt6BuildInternals REQUIRED COMPONENTS STANDALONE_TEST)`
- Main test declaration:
  - `qt_internal_add_test(tst_qcalendarwidget ...)`
  - Sources: `tst_qcalendarwidget.cpp`
  - Link libs: `Qt::Gui`, `Qt::Widgets`

**Dependencies**
- Qt internal CMake API (`qt_internal_add_test`).
- Qt modules: Widgets + Gui.
- Qt6 build internals package for standalone test mode.

**Integration role**
- Enables this test to run both inside qtbase’s normal test infrastructure and as a standalone build.

**Risks**
- Uses internal Qt build helpers; external consumers cannot reuse this unchanged.
- If test starts using additional modules (Core is indirect), missing explicit linkage may surface in stricter toolchains.

**Study notes**
- Pattern matches many Qt autotests: dual-mode (in-tree + standalone) with minimal per-test CMake.

---

### FILE: `sources/desktop/qtbase/tests/auto/widgets/widgets/qcalendarwidget/tst_qcalendarwidget.cpp`

**Purpose**
- Regression and behavior test suite for `QCalendarWidget`, covering API setters/getters, navigation behavior, locale-driven first-day-of-week logic, text formatting APIs, UI interaction via child widgets, and geometry effects from margins.

**Important symbols/configuration**
- Test class: `tst_QCalendarWidget : QObject` with slots:
  - `getSetCheck`, `buttonClickCheck`, `setTextFormat`, `resetTextFormat`, `setWeekdayFormat`,
    `showPrevNext_data`, `showPrevNext`, `firstDayOfWeek`, `contentsMargins`.
- Data-driven navigation test:
  - `typedef void (QCalendarWidget::*ShowFunc)();`
  - `Q_DECLARE_METATYPE(ShowFunc)`
  - `showPrevNext_data()` builds rows for month/year navigation and current-date-relative cases.
- Signal verification:
  - `QSignalSpy` on `selectionChanged()`.
- Locale safety:
  - `qScopeGuard` restores global default `QLocale`.
- Android-specific guard:
  - `QSKIP` in `showPrevNext()` under `Q_OS_ANDROID` referencing `QTBUG-102258`.
- Test entry:
  - `QTEST_MAIN(tst_QCalendarWidget)` and moc include.

**Dependencies**
- Qt Test framework (`QTest`, QCOMPARE/QVERIFY, data tables, UI event simulation).
- Widgets internals exposed by object names:
  - `qt_calendar_prevmonth`, `qt_calendar_nextmonth`, `qt_calendar_yearbutton`,
    `qt_calendar_yearedit`, `qt_calendar_calendarview`.
- Core/GUI types: `QDate`, `QLocale`, `QTextCharFormat`, `QToolButton`, `QSpinBox`.

**Integration role**
- Serves as widget-level contract/regression coverage for `QCalendarWidget` behavior.
- Verifies both public API invariants and specific interactive behavior in rendered widget state.
- Guards historical bugs (`QTBUG-4058`, Android crash reference) from regressions.

**Risks**
- Brittle coupling to internal child `objectName`s can break tests after internal UI refactors without API regression.
- Date-dependent assertions use `QDate::currentDate()`, which can be sensitive around midnight/timezone in CI.
- Global locale mutation (`QLocale::setDefault`) is restored, but still increases cross-test interference risk if tests run with shared process state.
- Platform-conditional skip leaves Android behavior partially unverified.

**Study notes**
- `resetTextFormat()` uses `setDateTextFormat(QDate(), QTextCharFormat())` as a global reset mechanism.
- `showPrevNext` validates that navigation does not mutate `selectedDate` (important separation of visible page vs selection).
- `contentsMargins()` checks `minimumSizeHint` delta exactly equals added margins (`+QSize(30,35)`), confirming layout sizing contract.
- `buttonClickCheck()` explicitly simulates year edit via double-click and spinbox typing, then click-away commit flow.

