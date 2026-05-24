# Research: sources/desktop/qtbase/tests/auto/widgets/widgets/qsplitter/tst_qsplitter.cpp

Source group: `group-016833-89b638d72cdd`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/desktop/qtbase/tests/auto/widgets/widgets/qsplitter/.gitignore`
- Purpose: Ignores the built test executable `tst_qsplitter` in this test directory.
- Important symbols/configuration: Single ignore entry `tst_qsplitter`.
- Dependencies: Depends on local build artifacts being produced in-source (or partially in-source).
- Integration role: Keeps test tree clean when running Qt autotests locally.
- Risks: If build output naming changes, stale binaries may stop being ignored.
- Study notes: Tiny but signals that this test may be run directly from this folder during development.

## `sources/desktop/qtbase/tests/auto/widgets/widgets/qsplitter/BLACKLIST`
- Purpose: Disables specific test cases on Android for known issue `QTBUG-87432`.
- Important symbols/configuration: Blacklists `replaceWidget` and `replaceWidgetWithSplitterChild` on `android`.
- Dependencies: Qt test blacklisting mechanism and bug tracker reference.
- Integration role: Prevents known platform-failing cases from breaking CI signal globally.
- Risks: Blacklists can outlive fixes and hide regressions if not revisited.
- Study notes: The disabled cases both exercise `replaceWidget` paths, suggesting Android-specific event/layout behavior differences.

## `sources/desktop/qtbase/tests/auto/widgets/widgets/qsplitter/CMakeLists.txt`
- Purpose: Defines and wires the `tst_qsplitter` autotest target.
- Important symbols/configuration:  
  - Standalone test bootstrap via `Qt6BuildInternals` when outside full Qt build.  
  - `qt_internal_add_test(tst_qsplitter ...)` with `Qt::Gui` and `Qt::Widgets`.  
  - Test data registration: `extradata.txt`, `setSizes3.dat`.
- Dependencies: CMake >= 3.16 (standalone path), Qt internal build macros, Widgets/Gui modules.
- Integration role: Ensures test source and data files are packaged into Qt’s automated test infrastructure.
- Risks: Missing or misregistered test data will silently weaken coverage (especially `setSizes3.dat`-driven matrix checks).
- Study notes: `setSizes3.dat` is explicitly consumed by test code; `extradata.txt` is listed here but not visible in this work item.

## `sources/desktop/qtbase/tests/auto/widgets/widgets/qsplitter/setSizes3.dat`
- Purpose: Large table-driven dataset for `setSizes_data()` / `setSizes()` validation of splitter sizing outcomes.
- Important symbols/configuration: Each row block appears to encode:  
  `dataName` → `minimumSizes(3)` → `splitterSizes(3)` → `expectedSizes(3)` → `collapsibleStates(3)` → `childrenCollapse(0/1)`.
- Dependencies: Parsed by `QTextStream` in `tst_qsplitter.cpp`; assumes fixed-width 3-widget cases.
- Integration role: Provides broad combinatorial coverage for min sizes, requested sizes, collapsible flags, and global children-collapsible behavior.
- Risks:  
  - Format is positional and brittle; a malformed row can desync parsing.  
  - Encodes many magic numeric expectations that are hard to audit manually.  
  - Tightly coupled to current splitter sizing algorithm; legitimate algorithm changes can cause massive diff churn.
- Study notes: Dataset includes multiple collapsible-state patterns (`1 1 1`, `1 1 0`, `1 0 1`) and many edge-like zero/large inputs, indicating regression-history-driven coverage.

## `sources/desktop/qtbase/tests/auto/widgets/widgets/qsplitter/tst_qsplitter.cpp`
- Purpose: Comprehensive Qt Widgets autotest suite for `QSplitter` behavior, including API semantics, geometry/sizing, state persistence, visibility, replacement, and regression bugs.
- Important symbols/configuration:  
  - Test class: `tst_QSplitter` with data-driven and scenario tests.  
  - Helpers: `MyFriendlySplitter` (exposes protected APIs), `EventCounterSpy` (counts resize/paint), `TestSplitterStyle` (overrides splitter-width metric), `MyTextEdit` (custom size hints).  
  - Data providers: `setSizes_data()`, `saveState_data()`, `replaceWidget*_data()`, etc.  
  - Uses `QFINDTESTDATA("setSizes3.dat")` and `QTEST_MAIN`.
- Dependencies: Qt Test (`QTest`, `QSignalSpy`), Qt Widgets stack (`QSplitter`, layout, scroll areas, text widgets, styles, screens), event loop timing (`qWait`, `QTRY_*`, window-exposed/active waits).
- Integration role: Acts as regression guard for multiple historical bugs (`QTBUG-87432`, `QTBUG-102249`, `QTBUG-40132`, `task187373`, `task169702`, `QTBUG-4101`) and core splitter invariants.
- Risks:  
  - Timing/UI-event sensitivity (`qWait(100)`, exposure waits) may be flaky on slow/virtualized CI.  
  - Tests rely on internal splitter handle behavior and style metrics, which can vary by platform/style plugin.  
  - Some checks assert exact paint/resize counts; fragile against benign event-delivery differences.
- Study notes:  
  - `replaceWidget` tests are especially strict on geometry, visibility, parent ownership, and event side effects.  
  - `saveState/restoreState` verifies both round-trip correctness and corrupted-state rejection.  
  - `autoAdd` and layout warning tests document intended-but-discouraged usage boundaries.

