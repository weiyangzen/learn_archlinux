# Research: sources/desktop/qtbase/tests/auto/corelib/itemmodels/qconcatenatetablesproxymodel/tst_qconcatenatetablesproxymodel.cpp

Source group: `group-015255-589189ca7e42`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE: `sources/desktop/qtbase/tests/auto/corelib/itemmodels/qconcatenatetablesproxymodel/CMakeLists.txt`

**Purpose**
- Defines the Qt autotest target `tst_qconcatenatetablesproxymodel` for validating `QConcatenateTablesProxyModel` behavior.

**Important symbols/configuration**
- Conditional standalone setup:
  - `if(NOT QT_BUILD_STANDALONE_TESTS AND NOT QT_BUILDING_QT)` then declares `cmake_minimum_required`, `project(...)`, and `find_package(Qt6BuildInternals ... STANDALONE_TEST)`.
- Test registration:
  - `qt_internal_add_test(tst_qconcatenatetablesproxymodel ...)`
  - Source: `tst_qconcatenatetablesproxymodel.cpp`
  - Linked lib: `Qt::Gui` (needed for model classes used by test).

**Dependencies**
- Qt internal build macros (`qt_internal_add_test`).
- `Qt6BuildInternals` when built outside full Qt build context.
- `Qt::Gui` module.

**Integration role**
- Build-system entrypoint that plugs this test into Qt’s auto-test suite and supports both in-tree and standalone execution flows.

**Risks**
- Internal macro/package coupling: changes in Qt build internals can break standalone test setup.
- Minimal linking (`Qt::Gui` only) assumes transitive availability of needed test/runtime components.

**Study notes**
- This file is intentionally thin; most behavioral coverage is in the `.cpp` test body.
- Useful as pattern for other Qt test CMake files with dual in-tree/standalone support.

---

### FILE: `sources/desktop/qtbase/tests/auto/corelib/itemmodels/qconcatenatetablesproxymodel/tst_qconcatenatetablesproxymodel.cpp`

**Purpose**
- Comprehensive regression and behavior test suite for `QConcatenateTablesProxyModel`.
- Verifies row-concatenation semantics across multiple source models, signal propagation, mapping, model reset/layout behavior, drag-and-drop forwarding, and role-name merging.

**Important symbols/configuration**
- Helper utilities:
  - `extractRowTexts`, `extractColumnTexts`: compact model content assertions.
  - `rowSpyToText`: normalizes row/column signal payloads from `QSignalSpy`.
- Test class: `tst_QConcatenateTablesProxyModel` with many `private slots` tests.
- Fixture models:
  - `mod`, `mod2`, `mod3` initialized in `init()` with deterministic data/headers/role names.
- Sanity checker:
  - `QAbstractItemModelTester` attached in many tests to detect model contract violations.
- Data-driven tests:
  - `shouldPropagateDropOnItem_data`, `shouldPropagateDropAfterLastRow_data`.
- Edge/regression classes/tests:
  - `RefuseRowsProxy` (`filterAcceptsRow` always false) for QTBUG-134210.
  - `qtbug91788`, `qtbug91878`, `createPersistentOnLayoutAboutToBeChanged` (QTBUG-93466).

**Dependencies**
- Qt model/view + test infrastructure:
  - `QConcatenateTablesProxyModel`, `QSortFilterProxyModel`, `QIdentityProxyModel`, `QTransposeProxyModel`,
    `QStandardItemModel`, `QStringListModel`, `QItemSelectionModel`,
    `QSignalSpy`, `QTest`, `QAbstractItemModelTester`, `QMimeData`.
- Meta type registration:
  - `Q_DECLARE_METATYPE(QModelIndex)` for spy/introspection in tests.

**Integration role**
- Acts as contract-level guard for `QConcatenateTablesProxyModel` behavior inside `qtbase/corelib/itemmodels`.
- Ensures compatibility when composed with other proxies (`QSortFilterProxyModel`, transpose, identity), which is critical for real Qt model stacks.
- Protects against regressions in signal/index stability required by Qt views and selection/persistent-index consumers.

**Behavioral coverage highlights**
- Aggregation and shape:
  - Correct row stacking across sources.
  - Column count equals smallest source column count (important truncation rule).
  - Header data propagation and updates.
- Mutation propagation:
  - `dataChanged`, `setData`, `setItemData`, row/column insert/remove, row moves.
  - Model reset behavior when underlying proxy source changes.
- Layout and selection/persistent index:
  - Layout change forwarding and selection remapping.
  - Persistent index validity across layout changes.
- Drag-and-drop:
  - Drop on item, between items, at model boundaries, and after last row (`-1` and `rowCount` cases).
- Role-name handling:
  - Merge from sources and removal update when a source is detached.

**Risks / nuanced points**
- Assertions rely on exact signal counts/order and exact index coordinates; internal implementation refactors can require careful test updates even if user-visible behavior is unchanged.
- Helper string extraction assumes simple one-character cell content; adequate here but brittle if reused with richer data.
- Some paths intentionally encode non-ideal upstream behavior compatibility (e.g., accepting `destRow == rowCount`), which can preserve quirks.
- Column-move case documents fallback to layout change instead of true column-move signal emission; this is subtle and easy to regress.
- Tests are guiless but still link GUI module; environment/module changes could affect build assumptions.

**Study notes**
- Read this suite as a behavioral spec for `QConcatenateTablesProxyModel`, especially:
  - column truncation rule,
  - source-model boundary mapping for DnD and move signals,
  - reset vs incremental change expectations.
- Regression tests tied to QTBUG IDs are high-value anchors for understanding historically fragile interactions with proxy chains and persistent indexes.

