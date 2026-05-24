# Research: sources/desktop/qtbase/tests/auto/corelib/itemmodels/qtransposeproxymodel/tst_qtransposeproxymodel.cpp

Source group: `group-015265-5797066bd0fb`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/desktop/qtbase/tests/auto/corelib/itemmodels/qtransposeproxymodel/CMakeLists.txt`

- **Purpose**: Defines the `tst_qtransposeproxymodel` auto-test target for Qt’s `QTransposeProxyModel`.
- **Important configuration/symbols**:
  - Guard for standalone mode: `if(NOT QT_BUILD_STANDALONE_TESTS AND NOT QT_BUILDING_QT)`.
  - Bootstraps standalone test builds with `Qt6BuildInternals` + `STANDALONE_TEST`.
  - Registers test via `qt_internal_add_test(...)`.
  - Test source: `tst_qtransposeproxymodel.cpp`.
  - Linked module: `Qt::Gui`.
- **Dependencies**:
  - Qt internal CMake API (`qt_internal_add_test`).
  - Qt build-internals package for out-of-tree test execution.
- **Integration role**:
  - Connects this test into Qt’s test harness in both in-tree and standalone build contexts.
- **Risks**:
  - Tight coupling to Qt internal build macros can break if internal test CMake APIs change.
  - `Qt::Gui` link requirement may be non-obvious for a “corelib/itemmodels” test.
- **Study notes**:
  - Good reference for dual-mode Qt test CMake setup (in-repo vs standalone).
  - Minimal target definition; almost all behavior lives in the C++ test file.

## FILE: `sources/desktop/qtbase/tests/auto/corelib/itemmodels/qtransposeproxymodel/tst_qtransposeproxymodel.cpp`

- **Purpose**: Comprehensive behavioral regression suite for `QTransposeProxyModel`, validating transpose semantics across list/table/tree models, structural mutations, mapping, headers, item roles, sorting, moves, and persistent index behavior.
- **Important symbols/configuration**:
  - Test class: `tst_QTransposeProxyModel` with many `private slots` test cases.
  - Model factories:
    - `createListModel()` uses `QStringListModel`.
    - `createTableModel()` uses `QStandardItemModel` with role-populated grid.
    - `createTreeModel()` builds multi-level data with multiple custom roles.
  - Core invariant helper: `testTransposed(baseModel, transposed, ...)` recursively checks row/column swap and role-preserving data mapping.
  - Initialization: `initTestCase()` registers metatypes for layout signal payloads.
  - Test runner macro: `QTEST_GUILESS_MAIN(...)`.
- **Dependencies**:
  - Qt Test stack: `QTest`, `QSignalSpy`, `QAbstractItemModelTester`.
  - Qt model classes: `QAbstractItemModel`, `QStandardItemModel`, `QStringListModel`, `QPersistentModelIndex`.
  - C++ STL: `std::shuffle`, `std::mt19937` for deterministic sort setup.
- **Integration role**:
  - Serves as contract tests for proxy-model adapters in Qt’s model/view architecture.
  - Verifies both directions of proxy-source API (`mapToSource`, `mapFromSource`, data mutation via base/proxy).
  - Ensures model-view signal semantics remain correct after transpose (insert/remove/move/layout/dataChanged).
- **Risk areas covered by tests**:
  - Row/column event inversion correctness (base row operations should appear as proxy column operations, and vice versa).
  - Parent/child index integrity in hierarchical models.
  - Header orientation remapping and `setHeaderData` delegation.
  - Persistent index stability across sort/layout change (`sortPersistentIndex`, `createPersistentOnLayoutAboutToBeChanged`, references QTBUG-93466).
  - `itemData`/`setItemData` role propagation and emitted roles list.
- **Potential gaps / residual risks**:
  - No explicit tests for null source model transitions (`setSourceModel(nullptr)` lifecycle behavior).
  - Limited explicit coverage for invalid move parameters/failure paths.
  - No stress/perf assertions for deep or large trees beyond correctness.
  - Span coverage only checks one fixed span transformation case.
- **Study notes**:
  - This file is a strong template for testing proxy-model signal remapping: pair `QSignalSpy` on both proxy and source and assert argument-level equivalence.
  - `QAbstractItemModelTester` is used per-test to catch model invariant issues early.
  - Deterministic RNG seed (`88`) makes sort behavior reproducible, useful for flaky-test prevention.


