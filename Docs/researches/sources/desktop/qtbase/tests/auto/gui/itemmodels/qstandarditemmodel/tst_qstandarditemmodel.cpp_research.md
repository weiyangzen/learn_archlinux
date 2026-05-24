# Research: sources/desktop/qtbase/tests/auto/gui/itemmodels/qstandarditemmodel/tst_qstandarditemmodel.cpp

Source group: `group-016179-25c54cede95a`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/desktop/qtbase/tests/auto/gui/itemmodels/qstandarditemmodel/.gitignore`
- **Purpose**: Ignores the built test executable `tst_qstandarditemmodel` in this test directory.
- **Important symbols/configuration**: Single entry `tst_qstandarditemmodel`.
- **Dependencies**: None at runtime; tied to local build artifact naming.
- **Integration role**: Keeps repo clean when building this auto-test locally/out-of-tree.
- **Risks**: If target name changes in CMake, ignore rule can go stale and binaries may appear as untracked files.
- **Study notes**: Confirms the canonical test target/binary name used by this suite.

### `sources/desktop/qtbase/tests/auto/gui/itemmodels/qstandarditemmodel/CMakeLists.txt`
- **Purpose**: Defines and wires the `tst_qstandarditemmodel` Qt auto-test.
- **Important symbols/configuration**:
  - Standalone guard: `if(NOT QT_BUILD_STANDALONE_TESTS AND NOT QT_BUILDING_QT)` bootstraps project + `Qt6BuildInternals`.
  - Test target: `qt_internal_add_test(tst_qstandarditemmodel ...)`.
  - Source list: `tst_qstandarditemmodel.cpp`.
  - Linked libs: `Qt::CorePrivate`, `Qt::Gui`, `Qt::GuiPrivate`, `Qt::Widgets`, `Qt::WidgetsPrivate`, `Qt::TestPrivate`.
- **Dependencies**: Requires Qt private/internal test infrastructure and private modules, not just public Qt APIs.
- **Integration role**: Registers this test in QtBase’s auto-test pipeline; private-linkage signals deep behavioral/API-contract testing.
- **Risks**: Private module linkage increases fragility across internal refactors; standalone/non-standalone path differences can mask config issues.
- **Study notes**: The private library set explains why the test file can include private headers and internal behavior checks.

### `sources/desktop/qtbase/tests/auto/gui/itemmodels/qstandarditemmodel/tst_qstandarditemmodel.cpp`
- **Purpose**: Comprehensive behavioral/regression suite for `QStandardItemModel` and related item-model semantics (rows/columns ops, headers, roles, sorting, persistent indexes, drag/drop, signal correctness).
- **Important symbols/configuration**:
  - Test class: `tst_QStandardItemModel` with `QTEST_MAIN`.
  - Shared fixture state: `m_model`, `persistent`, recorded signal metadata arrays (`rcParent/rcFirst/rcLast`), `currentRoles`.
  - Signal-capture helpers: `modelChanged(...)`, row/column about-to/after slots.
  - Data-driven tests: `insertRow_data`, `insertColumn_data`, `sort_data`, `sortRole_data`, `getSetItemData_data`, `setHeaderLabels_data`.
  - Property/binding coverage: `sortRoleBindings()` using `QProperty` and `QTestPrivate::testReadWritePropertyBasics`.
  - Regression-tagged tests: `taskQTBUG_45114_setItemData`, `signalsOnTakeItem` (QTBUG-89145), `createPersistentOnLayoutAboutToBeChanged` (QTBUG-93466), `takeChild` (QTBUG-117900).
  - Conditional internal test: `treeDragAndDrop()` under `#ifdef QT_BUILD_INTERNAL`, uses `QTreeView` private API (`qtreeview_p.h`).
- **Dependencies**:
  - Public Qt: `QStandardItemModel`, `QTreeView`, `QSignalSpy`, `QAbstractItemModelTester`, `QTest`.
  - Private/internal: `qabstractitemmodel_p.h`, `qpropertytesthelper_p.h`, `qtreeview_p.h`, plus private libs from CMake.
  - Widgets dependency for view/selection/drag-drop behavior.
- **Integration role**:
  - Acts as contract testbed for model/view correctness and signal ordering, especially around structural mutations.
  - Guards historical bug fixes and nuanced invariants (persistent index migration/invalidations, role-change emissions, take/move semantics).
  - Supports both API-level and model-invariant validation (`QAbstractItemModelTester` in selected tests).
- **Risks**:
  - Internal/private API usage makes parts of the suite sensitive to Qt internals and build flags.
  - `treeDragAndDrop` coverage is conditional (`QT_BUILD_INTERNAL`, drag/drop config), so some behavior is not always exercised.
  - Helper `compareItems()` iterates rows using `columnCount()` bounds; this can under-check non-square trees and reduce validation strength in drag/drop comparisons.
- **Study notes**:
  - The suite is broad; prioritize understanding by themes: insertion/removal signaling, header behavior, role semantics, persistent index lifecycle, sort/layout-change behavior, take/move ownership semantics.
  - Many tests assert *absence* of signals on no-op updates, which is as important as positive signaling.
  - Ownership/model-affiliation transitions (`setItem`, `takeItem`, `takeChild`, header item take/set) are central and repeatedly validated.

