# Research: sources/desktop/qtbase/tests/auto/corelib/itemmodels/qsortfilterproxymodel_recursive/tst_qsortfilterproxymodel_recursive.cpp

Source group: `group-015262-a5b246aa99d3`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/desktop/qtbase/tests/auto/corelib/itemmodels/qsortfilterproxymodel_recursive/.gitignore`
- **Purpose:** Ignores the generated test executable `tst_qsortfilterproxymodel_recursive` in this test directory.
- **Integration role:** Keeps build artifacts out of version control for this specific autotest.
- **Risk note:** Name differs from the CMake target (`tst_qsfpm_recursive`), so ignore coverage depends on actual produced binary name in the build system.

## FILE: `sources/desktop/qtbase/tests/auto/corelib/itemmodels/qsortfilterproxymodel_recursive/CMakeLists.txt`
- **Purpose:** Declares and wires the recursive `QSortFilterProxyModel` autotest target.
- **Important symbols/config:**
  - `QT_BUILD_STANDALONE_TESTS`, `QT_BUILDING_QT` gate standalone setup.
  - Standalone path sets `cmake_minimum_required(3.16)`, project `tst_qsfpm_recursive`, and `find_package(Qt6BuildInternals ... STANDALONE_TEST)`.
  - `qt_internal_add_test(tst_qsfpm_recursive ...)` with source `tst_qsortfilterproxymodel_recursive.cpp`.
  - Links `Qt::Gui` (for `QStandardItemModel`/item-model classes used in test).
- **Integration role:** Supports both in-tree Qt builds and standalone test builds with Qt build internals.
- **Risk note:** Target/executable naming inconsistency vs `.gitignore` may cause unignored artifacts in some build setups.

## FILE: `sources/desktop/qtbase/tests/auto/corelib/itemmodels/qsortfilterproxymodel_recursive/tst_qsortfilterproxymodel_recursive.cpp`
- **Purpose:** Regression and behavior test suite for recursive filtering in `QSortFilterProxyModel`, with focus on visibility propagation and emitted model signals.
- **Key symbols/components:**
  - `s_filterRole = Qt::UserRole + 1`: boolean role used as primary visibility criterion.
  - `ModelSignalSpy`: captures `rowsInserted/Removed`, `rowsAboutToBe*`, `rowsMoved`, `dataChanged`, `layoutChanged`, `modelReset` into normalized strings for exact assertions.
  - `TestModel : QSortFilterProxyModel`: enables `setRecursiveFilteringEnabled(true)` and overrides `filterAcceptsRow` to require `s_filterRole == true` plus base filtering.
  - `treeAsString(...)`: serializes model tree to bracket form (e.g. `[A[B*]]`) for compact state checks.
  - `fillModel(...)`: parser to construct `QStandardItemModel` from bracket-string fixtures.
  - `itemByText(...)`: recursive text lookup helper via `model.match`.
- **Dependencies:**
  - Qt Test (`QTest`, `QCOMPARE`, data-driven rows).
  - Qt model classes (`QSortFilterProxyModel`, `QStandardItemModel`, `QStandardItem`, `QModelIndex`).
  - Qt signal/slot system (`QObject`, `Q_OBJECT`).
- **Integration role in qtbase:**
  - Guards recursive filtering semantics against regressions for data changes, inserts/removes, ancestor/descendant visibility propagation, and signal ordering/content.
  - Includes a targeted regression (`testMapFromSourceOnHiddenRow`) for stale mapping behavior after `mapFromSource` on hidden indices.
- **Risk/fragility notes:**
  - Signal assertions are strict and order-sensitive; internal implementation refactors may break tests without functional regressions.
  - `fillModel` assumes well-formed input grammar; malformed fixtures could yield undefined structure.
  - `itemByText` returns first match only; duplicate labels in fixtures would make tests ambiguous.
  - Coverage is centered on column `0` and one custom role; multi-column or complex role interactions are not exercised here.
- **Study notes:**
  - Fixture grammar: bracketed hierarchy, space-separated siblings, `*` suffix marks `s_filterRole=true`.
  - Signal spy encodes row paths as 1-based display-index strings (`parent.child` style), making expected sequences readable and comparable.
  - Tests explicitly probe interactions of `recursiveFilteringEnabled` and `autoAcceptChildRows`, plus fallback to standard text filtering (`setFilterRole(Qt::DisplayRole)`, `setFilterFixedString`).

