# Research: sources/desktop/qtbase/tests/auto/widgets/util/qcompleter/tst_qcompleter.cpp

Source group: `group-016785-28c9201bc6bd`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE: `sources/desktop/qtbase/tests/auto/widgets/util/qcompleter/.gitignore`
- **Purpose:** Ignores the built test binary `tst_qcompleter` in this test directory.
- **Important symbols/configuration:** Single ignore entry: `tst_qcompleter`.
- **Dependencies:** Tied to local build outputs from CMake/Qt test build conventions.
- **Integration role:** Prevents accidental commit noise from compiled test artifacts.
- **Risks:** If binary name changes, stale artifacts may stop being ignored.
- **Study notes:** This is standard hygiene for in-tree Qt auto tests that produce per-test executables.

### FILE: `sources/desktop/qtbase/tests/auto/widgets/util/qcompleter/CMakeLists.txt`
- **Purpose:** Defines the `tst_qcompleter` auto-test target and standalone-test bootstrapping logic.
- **Important symbols/configuration:** `qt_internal_add_test(tst_qcompleter ...)`, source `tst_qcompleter.cpp`, link deps `Qt::Gui`, `Qt::Widgets`, `Qt::WidgetsPrivate`, `Qt::TestPrivate`.
- **Dependencies:** Requires Qt internal test infrastructure; standalone mode requires `Qt6BuildInternals` with `STANDALONE_TEST`.
- **Integration role:** Connects the test source to Qt’s test runner/build graph, including private API access needed for behavior-level widget tests.
- **Risks:** Use of private libs (`Qt::WidgetsPrivate`, `Qt::TestPrivate`) means tighter coupling to internal API changes.
- **Study notes:** The conditional `if(NOT QT_BUILD_STANDALONE_TESTS AND NOT QT_BUILDING_QT)` is the key portability hook for running inside vs outside the full Qt superbuild.

### FILE: `sources/desktop/qtbase/tests/auto/widgets/util/qcompleter/tst_qcompleter.cpp`
- **Purpose:** Comprehensive regression and behavior suite for `QCompleter` across model types, sorting modes, filtering modes, widgets, keyboard/mouse interaction, and historical Qt bug scenarios.
- **Important symbols/configuration:**  
  - `CsvCompleter`: custom `QCompleter` overriding `splitPath()` and `pathFromIndex()` to test comma-separated hierarchical completions.  
  - `tst_QCompleter`: main test class with many `private slots` for data-driven and scenario tests.  
  - `setSourceModel(ModelType)`: builds synthetic tree/history/file-system models (`CASE_SENSITIVELY_SORTED_MODEL`, `CASE_INSENSITIVELY_SORTED_MODEL`, `HISTORY_MODEL`, `FILESYSTEM_MODEL`).  
  - `filter(bool assync)` and `testRowCount()`: shared verification helpers; async retries for `QFileSystemModel`.  
  - Platform gates: frequent Wayland skips, plus Android/OHOS path helpers.
- **Dependencies:** Qt Test (`QTest`, `QSignalSpy`, `QTRY_*`), Qt Widgets UI classes, model/view stack (`QFileSystemModel`, `QStandardItemModel`, `QAbstractProxyModel`), private helpers (`qtesthelpers_p.h`, `QApplicationPrivate`), shared filesystem fixture (`../../../../shared/filesystem.h`).
- **Integration role:** Guards core completer behavior used by `QLineEdit`, `QComboBox`, and popup views; also prevents regressions in async filesystem completion and signal semantics (`activated` emission, disabled-item selection, focus/popup lifecycle).
- **Risks:**  
  - UI timing and focus-dependent tests can be flaky across platforms/window systems.  
  - Several tests are explicitly skipped/failing on Wayland, leaving coverage gaps there.  
  - File-system tests depend on async model notifications and environment-specific paths.  
  - Test bug risk: `QCOMPARE(completionCount, completionCount);` in `testRowCount()` is a no-op and does not validate expected count.
- **Study notes:**  
  - The file mixes API contract tests (`getSetCheck`) with high-level interaction/regression tests (`QTBUG_*`, `task*`).  
  - Data-driven `_data()` tables encode expected completion ordering under different case-sensitivity + sorting combinations; these are the best reference for engine semantics.  
  - `UnfilteredPopupCompletion` behavior is repeatedly contrasted with normal filtering; this is central to many assertions.

