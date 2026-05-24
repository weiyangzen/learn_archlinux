# Research: sources/desktop/qtbase/tests/auto/corelib/itemmodels/qrangemodel/tst_qrangemodel_testdata.cpp

Source group: `group-015259-1f3318f55946`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/desktop/qtbase/tests/auto/corelib/itemmodels/qrangemodel/CMakeLists.txt`
- Purpose: Defines `tst_qrangemodel` as a Qt auto-test target, with standalone bootstrap when not building inside full Qt.
- Important configuration: Skips test entirely for `QT_FEATURE_static`; links `Qt::Gui`; disables `UNITY_BUILD`.
- Toolchain gating: Raises C++ standard to 20/23/26 only when headers/toolchains are suitable (excludes INTEGRITY/VxWorks and GCC 10.2.0 issue path).
- Integration role: Build-time contract for all split test sources (`tst_qrangemodel*.cpp`, `data.h`).
- Risks: Static-build exclusion reduces coverage; C++ standard auto-selection can create platform-dependent test surface.

## `sources/desktop/qtbase/tests/auto/corelib/itemmodels/qrangemodel/data.h`
- Purpose: Core fixture/type lab for `QRangeModel` tests; defines row/item archetypes, tree protocols, ownership shapes, and mutable/read-only datasets.
- Important symbols/configuration: `asUPtr`/`asSPtr`; gadget/object types (`Item`, `MultiRoleGadget`, `Object`, `MetaObjectTuple`); `QRangeModel::RowOptions<>` and `QRangeModel::ItemAccess<>` specializations; tuple-protocol `get<>` + `std::tuple_size/tuple_element` adapters; `QRangeModelTest::ChangeAction` flags.
- Dependencies: Qt meta-object/property stack (`Q_GADGET`, `Q_OBJECT`, `Q_PROPERTY`), `QVariant` role maps, STL containers/`optional`/smart pointers, optional `<ranges>`.
- Integration role: Backing data for `createTestData()`, tree tests, drag/drop tests, ownership/connectivity behavior, and capability expectations.
- Risks: Heavy raw-pointer use in fixtures (intentional for ownership tests) can hide leaks/crashes if ownership assumptions drift; backup-copy strategy only for copy-assignable types; mixed pointer/reference fixtures are mutation-sensitive.
- Study notes: This file is effectively the semantic matrix for `QRangeModel` adaptability (plain values, tuple-like rows, QObject/metaobject rows, associative-role rows, and tree protocols).

## `sources/desktop/qtbase/tests/auto/corelib/itemmodels/qrangemodel/tst_qrangemodel.cpp`
- Purpose: Main behavior/spec test body for `QRangeModel` on flat/tabular data.
- Important symbols/configuration: `allIndexes`/`verifyPmiList` (persistent-index stability checks); data-driven slot pairs (`*_data`/test); local specializations (`ItemAccess<QPolygon>`, `RowOptions<QPoint>`, `RowOptions<MultiRoleObject>`, `ItemAccess<ItemAccessItem>`).
- Dependencies: QtTest (`QSignalSpy`, `QTest`), `QJsonDocument`, `QStringListModel`, optional `QAbstractItemModelTester`, optional C++ ranges.
- Integration role: Verifies dimensions, data roles, set/clear/itemData/modelData, insert/remove/move rows/columns, ownership semantics, role naming, auto-connect policy, sort/match behavior, ADL/range compatibility.
- Risks: Several platform/feature guards (`__cpp_lib_ranges`, `itemmodeltester`), known expected failures (`QEXPECT_FAIL`) and warning-dependent checks can make outcomes configuration-sensitive.
- Study notes: Treat as executable spec for `QRangeModel` mutability and ownership contracts, especially distinction between copy/ref/pointer/move construction.

## `sources/desktop/qtbase/tests/auto/corelib/itemmodels/qrangemodel/tst_qrangemodel.h`
- Purpose: Declares full test suite surface and shared helpers for split compilation units.
- Important symbols/configuration: `tst_QRangeModel` slots for core, tree, sort/match, drag-drop; `createTestData()`, `createTree()`, `makeTreeModel()`, `treeIntegrityCheck()`; shared `m_data` fixture.
- Dependencies: `data.h`, `QTest`, `QRangeModel`.
- Integration role: Central test-class contract used by `tst_qrangemodel.cpp`, `_testdata.cpp`, `_tree.cpp`, `_dragdrop.cpp`.
- Risks: Shared mutable fixture pointer requires strict per-test reinitialization discipline.

## `sources/desktop/qtbase/tests/auto/corelib/itemmodels/qrangemodel/tst_qrangemodel_dragdrop.cpp`
- Purpose: Focused verification of drag/drop action policy exposure and overrides.
- Important symbols/configuration: `dragDropActions_data()` defines expected default/possible action masks for fixed-size, fixed-column, and read-only models.
- Dependencies: `Factory` lambdas over `Data` fixture; `QRangeModel::setSupportedDragActions` / `setSupportedDropActions`.
- Integration role: Ensures action capabilities align with mutability/read-only traits from fixture model types.
- Risks: Validates action flags only; does not validate mime serialization/actual drop execution paths.

## `sources/desktop/qtbase/tests/auto/corelib/itemmodels/qrangemodel/tst_qrangemodel_testdata.cpp`
- Purpose: Generates the repository-wide data matrix used by most generic tests.
- Important symbols/configuration: Macro family `ADD_HELPER/ADD_*` builds `Factory`, expected row/column counts, `ChangeActions`, and header expectations; platform guards disable some variants on INTEGRITY/QNX; `createBackup()` hooks fixture restoration.
- Dependencies: `Data` from `data.h`, `QTest` row machinery, `Factory`/`ChangeActions`.
- Integration role: Defines canonical coverage across construction modes (copy/move/ref/pointer/unique/shared) and container archetypes, including tree special cases.
- Risks: Macro indirection can obscure per-row semantics; comment-marked TODO indicates shared-pointer row fixture reuse caveat; one guarded case notes build issue with backup overload on some OSes.
- Study notes: This file is the capability truth table; generic tests interpret `changeActions` as expected permissions.

## `sources/desktop/qtbase/tests/auto/corelib/itemmodels/qrangemodel/tst_qrangemodel_tree.cpp`
- Purpose: Tree/hierarchical model tests plus integrity validation helpers.
- Important symbols/configuration: `integrityCheck()` recursive parent-child validator; `TreeProtocol` enum; `createTree()` seeds both value-tree and pointer-tree forms; `makeTreeModel()` selects protocol/ownership mode.
- Dependencies: `tree_row` protocols from `data.h`, optional `QAbstractItemModelTester`.
- Integration role: Exercises tree-specific row insertion/removal/movement, branch migration, recursive match, sort stability with PMIs, and protocol customization paths.
- Risks: Pointer-tree mode depends on strict parent pointer maintenance and manual memory discipline; move operations intentionally invalidate transient indices, requiring careful re-fetch patterns.
- Study notes: Key learning area is protocol-driven tree traversal (`parentRow`/`childRows`) and how `QRangeModel` remains consistent across value vs pointer hierarchies.

