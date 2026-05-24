# Research: sources/desktop/qtbase/tests/auto/widgets/itemviews/qtreewidget/tst_qtreewidget.cpp

Source group: `group-016749-c14d0dd08476`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/desktop/qtbase/tests/auto/widgets/itemviews/qtreewidget/.gitignore`
- **Purpose**: Ignores the built test binary `tst_qtreewidget` in this test directory.
- **Important symbols/config**: Single ignore entry: `tst_qtreewidget`.
- **Dependencies**: Build artifact naming from Qt test build system.
- **Integration role**: Keeps repo clean when this specific auto test is compiled locally.
- **Risks**: If binary naming changes, stale artifacts may no longer be ignored.
- **Study notes**: Confirms test target name used elsewhere (`CMakeLists.txt`).

## `sources/desktop/qtbase/tests/auto/widgets/itemviews/qtreewidget/BLACKLIST`
- **Purpose**: Marks known failing/unstable test cases on specific platforms.
- **Important symbols/config**:
  - Section: `[setChildIndicatorPolicy]`
  - Platform: `wayland`
- **Dependencies**: Qt test blacklist mechanism + platform detection.
- **Integration role**: Prevents CI noise/failures for known Wayland-specific issue in `setChildIndicatorPolicy`.
- **Risks**: Can hide regressions if issue is fixed but blacklist remains.
- **Study notes**: Good candidate for periodic re-validation on modern Wayland compositors.

## `sources/desktop/qtbase/tests/auto/widgets/itemviews/qtreewidget/CMakeLists.txt`
- **Purpose**: Defines and wires the `tst_qtreewidget` auto test target.
- **Important symbols/config**:
  - Standalone gate:
    - `if(NOT QT_BUILD_STANDALONE_TESTS AND NOT QT_BUILDING_QT)...`
  - `find_package(Qt6BuildInternals ... STANDALONE_TEST)`
  - `qt_internal_add_test(tst_qtreewidget ...)`
  - Links: `Qt::Gui`, `Qt::Widgets`
- **Dependencies**: Qt6 internal CMake APIs and widget/gui modules.
- **Integration role**: Registers this test in Qt’s test infrastructure for both in-tree and standalone modes.
- **Risks**: Uses Qt internal CMake macro; portability outside Qt build ecosystem is limited.
- **Study notes**: Target/file naming aligns with `.gitignore` and test source.

## `sources/desktop/qtbase/tests/auto/widgets/itemviews/qtreewidget/tst_qtreewidget.cpp`
- **Purpose**: Comprehensive regression and behavior suite for `QTreeWidget`/`QTreeWidgetItem`, including many historical bug repros (`task...`, `QTBUG...`).
- **Important symbols/config**:
  - Test class: `tst_QTreeWidget` with many `private slots` test cases.
  - Helpers:
    - `PublicTreeWidget` exposing protected API (`indexFromItem`, `mimeData`, `sizeHintForColumn`).
    - `PublicTreeItem` exposing `emitDataChanged`.
    - `populate`, `fillTreeWidget`, `operator<<` tree construction helpers.
  - Qt test infra:
    - `QTEST_MAIN(tst_QTreeWidget)`, `QSignalSpy`, `QFETCH`/`*_data` table-driven tests.
    - Meta-type registration in `initTestCase()`.
  - Conditional coverage: `#if QT_CONFIG(draganddrop)` for `supportedDragActions`.
- **Dependencies**:
  - Core widget stack: `QTreeWidget`, `QTreeWidgetItem`, `QHeaderView`, `QStyledItemDelegate`, `QScrollBar`.
  - Event/render/test runtime: `QApplication`, `QTest`, `QCoreApplication::processEvents`, `QTRY_*`.
  - Model-level constructs: `QPersistentModelIndex`, layout/data change signals.
- **Integration role**:
  - Acts as a high-surface regression net for item-view behavior: selection/current item semantics, sorting stability, persistent index correctness, editing, visibility/expansion, item data roles, geometry/painting, drag-drop actions, and crash-resistance scenarios.
  - Encodes expected signal contracts (`itemChanged`, `layoutChanged`, `headerDataChanged`, etc.) that guard model/view invariants.
- **Risks**:
  - GUI timing sensitivity (`show()`, `qWaitForWindowExposed`, `processEvents`, repaint counting) can be platform/CI fragile.
  - Some tests intentionally probe edge/crash paths with heavy mutation loops (`crashTest`, timed insertion/deletion).
  - Known backend variance acknowledged by `BLACKLIST` (Wayland case).
  - A few tests include comments questioning behavior (“should it be like this?”), indicating legacy/quirk-dependent assertions.
- **Study notes**:
  - Best read by theme:  
    1. **Structure ops** (add/take/remove/insert/clone/reparent)  
    2. **Selection/current/editing**  
    3. **Sorting + persistent indexes + stable ordering**  
    4. **Rendering/geometry/size hints**  
    5. **Historical bug regressions** (`task*`, `QTBUG*`)  
  - The file is both specification and compatibility record for long-standing `QTreeWidget` behavior.

