# Research: sources/desktop/qtbase/tests/auto/widgets/itemviews/qtablewidget/tst_qtablewidget.cpp

Source group: `group-016747-e05b372d84fe`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/desktop/qtbase/tests/auto/widgets/itemviews/qtablewidget/.gitignore`

- **Purpose**: Ignores the built test executable `tst_qtablewidget` in this test directory.
- **Important symbols/configuration**: Single entry `tst_qtablewidget`; no pattern wildcards.
- **Dependencies**: Tied to local build artifact naming from Qt test build rules.
- **Integration role**: Keeps source tree clean when running this specific auto test out-of-tree or in-source.
- **Risks**: If executable name changes, stale binary may stop being ignored.
- **Study notes**: Confirms expected target name matches `qt_internal_add_test(tst_qtablewidget ...)` in CMake.

## FILE: `sources/desktop/qtbase/tests/auto/widgets/itemviews/qtablewidget/CMakeLists.txt`

- **Purpose**: Defines and wires the `tst_qtablewidget` Qt auto test target.
- **Important symbols/configuration**:
  - Standalone guard: `if(NOT QT_BUILD_STANDALONE_TESTS AND NOT QT_BUILDING_QT)`.
  - Standalone bootstrap: `find_package(Qt6BuildInternals REQUIRED COMPONENTS STANDALONE_TEST)`.
  - Test target: `qt_internal_add_test(tst_qtablewidget ...)`.
  - Linked modules: `Qt::Gui`, `Qt::Widgets`.
- **Dependencies**: Qt build internals and Widgets/Gui libraries; source file `tst_qtablewidget.cpp`.
- **Integration role**: Registers this test into Qt’s autotest infrastructure, supporting both in-tree and standalone test builds.
- **Risks**: Build breakage if internals API/macros change; hidden coupling to Qt internal CMake functions.
- **Study notes**: Minimal, canonical Qt test CMake pattern; useful reference for other widget test targets.

## FILE: `sources/desktop/qtbase/tests/auto/widgets/itemviews/qtablewidget/tst_qtablewidget.cpp`

- **Purpose**: Comprehensive behavioral/regression test suite for `QTableWidget` and related model/view behavior.
- **Important symbols/configuration**:
  - Test class: `tst_QTableWidget` with many `private slots` test cases.
  - Shared fixture: `std::unique_ptr<QTableWidget> testWidget`, initialized in `initTestCase()`, reset in `init()`.
  - Helper types: `IntPair`, `IntList`, `IntIntList`; `Q_DECLARE_METATYPE(QTableWidgetSelectionRange)`.
  - Test helper classes:
    - `QObjectTableItem` (QObject + QTableWidgetItem) for ownership/lifetime checks via `QPointer`.
    - `QTableWidgetDataChanged` overrides `dataChanged()` to capture emitted role lists.
    - `TestTableWidget` exposes protected APIs (`mimeData`, `indexFromItem`, `keyPressEvent`) for direct testing.
    - `MoveOnlyTableWidget` (drag/drop capability test, behind `QT_CONFIG(draganddrop)`).
  - Version/config gates:
    - `#if QT_VERSION >= QT_VERSION_CHECK(6, 0, 0)` for `clearItemData()`.
    - `#if QT_CONFIG(draganddrop)` for drag action behavior.
- **Dependencies**:
  - Qt Widgets/model-view stack: `QTableWidget`, `QTableWidgetItem`, `QHeaderView`, `QAbstractItemModel`, `QPersistentModelIndex`.
  - Qt test tooling: `QTest`, `QSignalSpy`, `QTRY_COMPARE`, synthetic key/mouse input.
  - Data/mime/serialization: `QMimeData`, `QDataStream`.
- **Integration role**:
  - Validates core contract areas: row/column sizing bounds, item insertion/removal/take semantics, ownership transfer, selection over hidden/spanned cells, sorting and persistent index stability, model signals (`dataChanged`, `layoutChanged`, `rowsMoved`), editor/widget geometry sync, mime payload consistency, incremental keyboard search, and row moving APIs.
  - Contains historical bug regression tests (`QTBUG-255`, `QTBUG-93466`, `QTBUG-113209`, plus `task*` legacy cases).
- **Risks / fragile points**:
  - UI timing sensitivity (`show()`, `qWaitForWindowExposed`, `processEvents`, keyboard input intervals) can cause platform/style-dependent flakes.
  - Some assertions rely on exact signal counts/order, sensitive to implementation refactors.
  - Tests of hidden rows + sorting + persistent indexes are high-value but brittle if internal sorting policy changes.
  - Extensive table-driven cases improve coverage but can obscure intent without tracing each `newRow` dataset.
- **Study notes**:
  - Good map of expected `QTableWidget` semantics under mutation + sorting.
  - `setItemWithSorting()` is key for understanding differences between replacing item objects vs editing existing item data (different signal expectations).
  - `moveRowsInvalid_data()` is a compact checklist of model move precondition failures.
  - Ownership tests using `QPointer` are especially useful when auditing deletion/lifetime behavior in item views.

