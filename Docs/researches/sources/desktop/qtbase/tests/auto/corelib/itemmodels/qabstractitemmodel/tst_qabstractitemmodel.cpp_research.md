# Research: sources/desktop/qtbase/tests/auto/corelib/itemmodels/qabstractitemmodel/tst_qabstractitemmodel.cpp

Source group: `group-015253-47b02ff6cda4`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/desktop/qtbase/tests/auto/corelib/itemmodels/qabstractitemmodel/.gitignore`
- **Purpose**: Ignores the built test executable `tst_qabstractitemmodel` in this test directory.
- **Important symbols/config**: Single entry `tst_qabstractitemmodel`.
- **Dependencies**: None directly; tied to local build output naming.
- **Integration role**: Keeps repo clean when building this auto-test locally/out-of-tree.
- **Risks**: If binary name changes, stale artifacts may no longer be ignored.
- **Study notes**: Confirms expected target name used by CMake and Qt test harness.

### `sources/desktop/qtbase/tests/auto/corelib/itemmodels/qabstractitemmodel/CMakeLists.txt`
- **Purpose**: Defines and wires the `tst_qabstractitemmodel` Qt auto-test target.
- **Important symbols/config**:
  - Standalone guard: `if(NOT QT_BUILD_STANDALONE_TESTS AND NOT QT_BUILDING_QT) ...`
  - `qt_internal_add_test(tst_qabstractitemmodel ...)`
  - Sources include local test plus shared helper model: `dynamictreemodel.cpp/.h`.
  - Links: `Qt::Gui`, `Qt::TestPrivate`.
- **Dependencies**:
  - Qt test infra (`Qt6BuildInternals`, `STANDALONE_TEST` component in standalone mode).
  - Shared test utility under `tests/auto/other/qabstractitemmodelutils`.
- **Integration role**: Registers this test into QtBase’s auto-test suite and ensures required private test APIs are available.
- **Risks**:
  - Uses private testing module (`Qt::TestPrivate`), so internal API shifts can break build/test.
  - Relative paths to shared helper files are brittle if directory layout changes.
- **Study notes**: Minimal, standard Qt internal test CMake; good entry point for dependency mapping.

### `sources/desktop/qtbase/tests/auto/corelib/itemmodels/qabstractitemmodel/tst_qabstractitemmodel.cpp`
- **Purpose**: Broad regression/contract test suite for `QAbstractItemModel` core behavior (indexing, data access, insert/remove/move/reset semantics, persistent indexes, mime drop, role names, signal behavior, `checkIndex`, `QModelRoleDataSpan`, `multiData`, and `compareData` ordering).
- **Important symbols/config**:
  - Main test class: `tst_QAbstractItemModel` with many `private slots` test cases.
  - Local helper model: `QtTestModel : QAbstractItemModel` (table-like implementation to exercise base-class defaults and signal protocols).
  - Uses shared tree utility model/commands: `DynamicTreeModel`, `ModelInsertCommand`, `ModelMoveCommand`, `ModelResetCommandFixed`, `ModelChangeChildrenLayoutsCommand`.
  - Conditional coverage:
    - `#if QT_CONFIG(sortfilterproxymodel)` for proxy move/reset behavior.
    - `#if QT_CONFIG(proxymodel)` for reset/listener checks.
  - Additional helper classes:
    - `ModelWithCustomRole`, `CustomRoleModel`, `OverrideRoleNamesAndDragActions`, `OverrideDropActions`.
    - `SignalConnectionTester`, `SignalArgumentChecker`, `NonMultiDataRoleModel`.
  - Ends with `QTEST_MAIN(tst_QAbstractItemModel)`.
- **Dependencies**:
  - QtCore/Gui/Test modules, plus private headers (`qabstractitemmodel_p.h`, `qcomparisontesthelper_p.h`).
  - `QSignalSpy`, `QMimeData`, regex/collation/date-time/color/pixmap types for cross-type compare tests.
- **Integration role**:
  - Acts as a central behavioral safety net for model-view internals.
  - Verifies persistent index relocation logic across complex row/column/tree moves.
  - Validates default fallback implementations (`multiData`, `supportedDragActions` fallback).
- **Risks / fragility**:
  - Heavy reliance on signal argument ordering and precise persistent-index row math; small internal behavior changes can cause large failure surface.
  - Some tests are locale/time dependent (`QDate::currentDate`, `QDateTime::currentDateTime`, `QCollator` behavior); potential platform variability.
  - Contains known edge-case annotations:
    - FIXME in duplicate-selection drop behavior.
    - `QEXPECT_FAIL` for known bugs (`QTBUG-146912`, date-vs-datetime compare nuance).
  - Uses private APIs and internal command helpers, so refactors in Qt internals can invalidate assumptions.
- **Study notes**:
  - High-value sections for model semantics: `testMove*` family, `complexChangesWithPersistent`, `testChildrenLayoutsChanged`.
  - API evolution hotspots: `modelRoleDataSpanConstruction`, `multiData`, `compareData_data/compareData`.
  - Good reference for expected signal contracts (`rowsAboutToBeMoved/rowsMoved`, reset/layout signals) and for writing custom model conformance tests.

