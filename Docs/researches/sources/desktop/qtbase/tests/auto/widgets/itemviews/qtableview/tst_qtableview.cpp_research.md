# Research: sources/desktop/qtbase/tests/auto/widgets/itemviews/qtableview/tst_qtableview.cpp

Source group: `group-016746-7a7a7f9ecfc9`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/desktop/qtbase/tests/auto/widgets/itemviews/qtableview/.gitignore`
- **Purpose:** Ignores the built test executable `tst_qtableview` in this test directory.
- **Important symbols/config:** Single ignore entry: `tst_qtableview`.
- **Dependencies:** None (Git metadata behavior only).
- **Integration role:** Keeps local/in-tree test builds from polluting repo status.
- **Risks:** If build output name changes, stale binaries may stop being ignored.
- **Study notes:** Very standard for Qt auto-test folders that produce one test binary.

## `sources/desktop/qtbase/tests/auto/widgets/itemviews/qtableview/BLACKLIST`
- **Purpose:** Marks known platform-specific failing/unstable tests.
- **Important symbols/config:**  
  - `[moveCursorBiggerJump]` disabled on `osx`  
  - `[mouseWheel:scroll down per pixel]` disabled on `macos`
- **Dependencies:** Qt test blacklist mechanism (`BLACKLIST` file consumed by test runner tooling).
- **Integration role:** Preserves CI signal by suppressing expected failures on macOS variants.
- **Risks:** Uses both `osx` and `macos` labels; if platform tags diverge in tooling, one block may not match as intended.
- **Study notes:** Entries map directly to data-row names / test function cases in `tst_qtableview.cpp`.

## `sources/desktop/qtbase/tests/auto/widgets/itemviews/qtableview/CMakeLists.txt`
- **Purpose:** Defines and wires the `tst_qtableview` auto-test target.
- **Important symbols/config:**  
  - Standalone-test bootstrap path (`Qt6BuildInternals`, `STANDALONE_TEST`)  
  - `qt_internal_add_test(tst_qtableview ...)`
  - Links both public and private Qt modules: `CorePrivate`, `GuiPrivate`, `TestPrivate`, `WidgetsPrivate`.
- **Dependencies:** Qt internal build system + private APIs required by test internals.
- **Integration role:** Makes this test runnable both inside qtbase superbuild and standalone test mode.
- **Risks:** Private module linkage can break with Qt internals refactors.
- **Study notes:** Presence of private libs explains direct access to private classes/macros in the test source.

## `sources/desktop/qtbase/tests/auto/widgets/itemviews/qtableview/tst_qtableview.cpp`
- **Purpose:** Comprehensive regression and behavior test suite for `QTableView`/`QTableWidget` covering navigation, selection, spans, headers, scrolling, resizing, editing, sorting, model mutations, and historical QTBUG regressions.
- **Important symbols/config:**  
  - **Helper model/view types:** `QtTestTableModel`, `QtTestTableView`, `QtTestItemDelegate`, plus scenario-specific subclasses (`TableViewWithCursorExposed`, `DeselectTableWidget`, `QTableViewSelectCells`, etc.).  
  - **Private API hooks:** `QTableViewPrivate`, `QObjectPrivate`, `QApplicationPrivate`, `qapplication_p.h`, `qtablewidget_p.h`, `qtesthelpers_p.h`.  
  - **Internal consistency guard:** `VERIFY_SPANS_CONSISTENCY` (active under `QT_BUILD_INTERNAL`).  
  - **Feature gates:** `#if QT_CONFIG(shortcut)`, `#if QT_CONFIG(wheelevent)`, `#if QT_CONFIG(textmarkdownwriter)`.  
  - **Data-driven test style:** heavy use of `_data()` tables (`QTest::newRow`) and many edge-case permutations.
- **Dependencies:** Qt Core/Gui/Widgets/Test modules, private widget internals, event simulation via `QTest`, models (`QStandardItemModel`, proxy models), headers/scrollbars/delegates.
- **Integration role:** Acts as a high-value safety net for itemview behavior; many tests are explicit bug regression locks (`taskQTBUG_*`, `task*` methods).
- **Risks:**  
  - GUI timing/exposure dependence (`qWaitForWindowExposed/Active`, manual waits) can be flaky in CI/headless envs.  
  - Private API coupling raises maintenance cost across internal refactors.  
  - Some comments acknowledge nondeterminism or incomplete datasets (e.g., “may occasionally pass even if bug is present”, “### expand dataset”).  
  - Very large monolithic file increases change risk and review complexity.
- **Study notes:**  
  - Core behavioral clusters to read first: `moveCursor*`, `selection*`, `span*`, `scrollTo/indexAt/visualRect`, `taskQTBUG_*`.  
  - `QtTestTableModel::invalidIndexEncountered` is used to detect hidden invalid-access regressions during structural changes.  
  - `fetchMore`, `setCurrentIndex`, and header swap/hide tests capture subtle model-view contract details often broken by refactors.

