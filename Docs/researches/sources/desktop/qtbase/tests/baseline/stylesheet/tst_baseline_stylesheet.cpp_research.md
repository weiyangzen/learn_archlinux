# Research: sources/desktop/qtbase/tests/baseline/stylesheet/tst_baseline_stylesheet.cpp

Source group: `group-016858-711e0db179d6`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE: `sources/desktop/qtbase/tests/baseline/stylesheet/CMakeLists.txt`

- **Purpose:** Defines the CMake-based `tst_baseline_stylesheet` baseline GUI test target and packages stylesheet/image test assets.
- **Important symbols/config:** `file(GLOB_RECURSE ... qss/*)` collects all stylesheet test data; conditional standalone setup via `Qt6BuildInternals`; `qt_internal_add_test(...)` wires sources/libs/testdata; `qt6_add_resources(...)` embeds icon PNGs under resource prefix `/`.
- **Dependencies:** Qt modules `Gui`, `Widgets`, `WidgetsPrivate`, `Network`; shared baseline helpers from `../shared/*`.
- **Integration role:** CMake build-system entry for this test suite in Qt’s baseline test infrastructure; ensures both filesystem test data (`qss/*`) and compiled resources (`:/icons/...`) are available.
- **Risks:** Recursive glob can silently include unintended files; use of `WidgetsPrivate` ties test to internal API stability; dual packaging path (TESTDATA + resources) can drift if icon/data lists diverge.
- **Study notes:** Compare with `.pro` file to confirm parity during qmake/CMake migration; validate resource list consistency with `icons.qrc`.

### FILE: `sources/desktop/qtbase/tests/baseline/stylesheet/icons.qrc`

- **Purpose:** Declares Qt resource collection for four icon PNGs used in widget/menu rendering tests.
- **Important symbols/config:** `<RCC version="1.0">`, one `<qresource>` block, `<file>` entries for `align-center/left/right` and `arrow-up`.
- **Dependencies:** Qt resource system (`rcc`); runtime lookups like `QIcon(":/icons/align-left.png")`.
- **Integration role:** qmake-era resource manifest (`stylesheet.pro` uses `RESOURCES += icons.qrc`), functionally mirrored by `qt6_add_resources` in CMake.
- **Risks:** If updated independently from CMake resource list, build-system mismatch can cause missing icons in one build path.
- **Study notes:** Keep this file and `CMakeLists.txt` resource entries synchronized.

### FILE: `sources/desktop/qtbase/tests/baseline/stylesheet/stylesheet.pro`

- **Purpose:** qmake project definition for the same `tst_baseline_stylesheet` test.
- **Important symbols/config:** `CONFIG += testcase`; `QT += widgets testlib gui-private`; `RESOURCES += icons.qrc`; includes shared baseline pri file; `TESTDATA += qss/*`.
- **Dependencies:** qmake toolchain, Qt Widgets/TestLib/private GUI APIs, shared baseline `.pri`.
- **Integration role:** Legacy/parallel build metadata for environments still using qmake; should stay behaviorally aligned with CMake target.
- **Risks:** Build-definition duplication versus CMake can create divergence in linked modules, sources, or test data coverage.
- **Study notes:** Useful for identifying required minimum module set and historical intent during build-system transitions.

### FILE: `sources/desktop/qtbase/tests/baseline/stylesheet/tst_baseline_stylesheet.cpp`

- **Purpose:** Implements baseline visual regression tests for stylesheet effects across key widgets (`QToolButton`, `QScrollArea`, `QTreeView`, `QHeaderView`, `QTableView`, `QListView`).
- **Important symbols/config:**  
  - `tst_Stylesheet : QWidgetBaselineTest` test fixture.  
  - `loadTestFiles()` dynamically creates data rows from `qss/*.qss` plus per-test subdirectory files.  
  - `doInit()` fetches `styleSheet` data and applies it to `testWindow()`.  
  - Baseline macros: `QBASELINE_TEST`, `QBASELINE_CHECK_DEFERRED`, `QBASELINETEST_MAIN`.  
  - `QFINDTESTDATA("qss/default.qss")` locates testdata root.
- **Dependencies:** Qt Widgets stack (`QToolButton`, `QTreeWidget`, `QTableWidget`, `QListView`, layouts, models), baseline framework headers (`qbaselinetest.h`, `qwidgetbaselinetest.h`), Qt Test (`QFETCH`, `QTest::addColumn`, row creation).
- **Integration role:** Core behavioral source that generates deterministic widget scenes, applies varying QSS inputs, and captures snapshots for baseline comparison.
- **Risks:**  
  - Visual baseline tests can be platform/style-engine sensitive (rendering differences across OS/theme/font/DPI).  
  - `styleSheetDir` is mutated with `cd()`/`cdUp()` in `loadTestFiles()`; logic assumes balanced directory navigation each call.  
  - Resource/file dependency split (`:/icons/...` and external `qss/*`) can fail if packaging changes.
- **Study notes:**  
  - Data-driven pattern is central: each test function reuses `loadTestFiles()` to run same scene under multiple stylesheets.  
  - `tst_QTreeView()` is the richest coverage: check states, disabled states, root decoration toggles, selection, and resized empty-area rendering.

