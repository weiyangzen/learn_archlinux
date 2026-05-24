# Research: sources/desktop/qtbase/tests/auto/corelib/itemmodels/qsortfilterproxymodel/tst_qsortfilterproxymodel.cpp

Source group: `group-015261-aa3268049bbb`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/desktop/qtbase/tests/auto/corelib/itemmodels/qsortfilterproxymodel/CMakeLists.txt`

- **Purpose**: Defines the `tst_qsortfilterproxymodel` autotest target for QtBase item-model behavior.
- **Key configuration**:
  - Supports both in-tree Qt builds and standalone test builds.
  - Standalone path bootstraps with `Qt6BuildInternals` + `STANDALONE_TEST`.
  - Registers test via `qt_internal_add_test(...)`.
- **Important sources**:
  - Main test: `tst_qsortfilterproxymodel.cpp`
  - Shared model utility: `dynamictreemodel.cpp/.h` from `tests/auto/.../qabstractitemmodelutils`.
- **Dependencies**:
  - `Qt::Gui`, `Qt::Widgets`, `Qt::TestPrivate`
- **Integration role**:
  - Hooks this test into Qt’s CI/autotest pipeline for `QSortFilterProxyModel` correctness and regressions.
- **Risk notes**:
  - Pulls in `Qt::TestPrivate` and internal helpers, so it is tightly coupled to Qt’s internal test infrastructure rather than public-only APIs.

---

## FILE: `sources/desktop/qtbase/tests/auto/corelib/itemmodels/qsortfilterproxymodel/tst_qsortfilterproxymodel.cpp`

- **Purpose**: Large conformance + regression suite for `QSortFilterProxyModel`, spanning sorting, filtering, mapping, signals, persistent indexes, selection behavior, model resets, row/column insert-remove-move, and binding/property behavior.
- **Important symbols / structure**:
  - Test fixture: `tst_QSortFilterProxyModel` with shared `m_model` (`QStandardItemModel`) and `m_proxy` (`QSortFilterProxyModel`).
  - Helpers:
    - `buildHierarchy`, `checkHierarchy` for tokenized tree shape verification (`"<"` / `">"` markers).
    - `setupFilter` wrapper for regular-expression setup.
    - `checkSortedTableModel`, `rowTexts`, `createStandardItemList`, `addEntry`.
  - Many custom proxy/model subclasses for focused scenarios:
    - `MyFilteredColumnProxyModel`, `EvenOddFilterModel`, `FilteredColumnProxyModel`, `FilterProxy`, `FilterProxy2`, `CustomDataProxy`, `ChangeIgnoringFilterModel`, `SelectionProxyModel`, etc.
    - Synthetic source models (`QtTestModel`, `StepTreeModel`, `DropOnOddRows`, `CustomStringListModel`, etc.) to control edge cases.
  - Extensive `QSignalSpy` assertions on exact signal counts/intervals and layout hints.
  - Multiple explicit QTBUG regression tests (e.g., `qtbug1548`, `qtbug35440`, `qtbug87781`, `QTBUG-93466`, etc.).
- **Dependencies**:
  - Core model/view classes (`QSortFilterProxyModel`, `QStandardItemModel`, `QStringListModel`, `QAbstractItemModel`).
  - UI widgets for behavioral checks (`QTreeView`, `QTableView`, `QComboBox`).
  - Testing infra (`QTest`, `QSignalSpy`, `QAbstractItemModelTester`, private property helper).
  - External helper model utilities from `dynamictreemodel.h`.
- **Integration role**:
  - Serves as a regression safety net for Qt model/view internals and signal semantics.
  - Verifies proxy behavior in single and chained-proxy topologies, including dynamic sort/filter and reset/layout interactions.
- **Risk notes**:
  - **High brittleness risk**: many tests assert precise signal ordering/counts; internal implementation shifts can break tests without user-visible regressions.
  - **GUI/event-loop sensitivity**: tests using `show()`, clicks, `processEvents()`, and window exposure can be timing-sensitive on CI.
  - **Maintenance load**: file is very large and heterogeneous; harder to isolate failures quickly.
  - **Coverage caveat**: focused on functional/signal correctness; little explicit stress for concurrency/perf beyond some large-row loops.
- **Study notes**:
  - Read by behavioral clusters: sort/filter basics -> hierarchical cases -> mutation propagation -> signal contracts -> persistent index safety -> binding/property semantics.
  - Pay attention to tests that force mapping (`rowCount()` calls) before mutation; many expectations depend on map materialization timing.
  - QTBUG-named tests are useful historical anchors for why specific assertions exist.

---

## FILE: `sources/desktop/qtbase/tests/auto/corelib/itemmodels/qsortfilterproxymodel/tst_qsortfilterproxymodel.h`

- **Purpose**: Declares the full test fixture API for the proxy-model test suite.
- **Important symbols/configuration**:
  - `tst_QSortFilterProxyModel : QObject` with `Q_OBJECT`.
  - Lifecycle slots: `initTestCase`, `cleanupTestCase`, `cleanup`.
  - Very broad private-slot matrix covering data-driven and non-data-driven tests.
  - Utility methods: `buildHierarchy`, `checkHierarchy`, `setupFilter`.
  - State:
    - `m_model` (`QStandardItemModel*`)
    - `m_proxy` (`QSortFilterProxyModel*`)
    - `m_filterType` (`FilterType`) declared in protected scope.
  - Meta/logging declarations:
    - `Q_DECLARE_METATYPE(QList<QPersistentModelIndex>)`
    - `Q_DECLARE_METATYPE(QAbstractItemModel::LayoutChangeHint)`
    - `Q_DECLARE_LOGGING_CATEGORY(lcItemModels)`
- **Dependencies**:
  - Includes `dynamictreemodel.h`, `QSortFilterProxyModel`, `QStandardItemModel`, `QLoggingCategory`.
- **Integration role**:
  - Contract surface for Qt Test’s auto-discovery of all `QSortFilterProxyModel` scenarios implemented in the `.cpp`.
- **Risk notes**:
  - Fixture carries many slots; easy for header/implementation drift when adding/removing tests.
  - `m_filterType` appears as shared state declaration; usage should be verified during deeper pass (not obvious in the shown implementation excerpts).

