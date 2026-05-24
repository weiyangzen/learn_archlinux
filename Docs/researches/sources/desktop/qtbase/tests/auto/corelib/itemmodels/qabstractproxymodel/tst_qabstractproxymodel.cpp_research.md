# Research: sources/desktop/qtbase/tests/auto/corelib/itemmodels/qabstractproxymodel/tst_qabstractproxymodel.cpp

Source group: `group-015254-bfd5343e558d`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/desktop/qtbase/tests/auto/corelib/itemmodels/qabstractproxymodel/.gitignore`
- **Purpose**: Ignores the local test executable `tst_qabstractproxymodel` produced by this test target.
- **Important symbols/config**: Single ignore entry: `tst_qabstractproxymodel`.
- **Dependencies**: Coupled to build output naming from Qt/CMake test target.
- **Integration role**: Keeps generated binary out of version control for this specific test directory.
- **Risks**: If executable name changes (toolchain/platform suffixing differences), ignore rule may miss artifacts.
- **Study notes**: Confirms expected test binary basename used by local builds.

### `sources/desktop/qtbase/tests/auto/corelib/itemmodels/qabstractproxymodel/CMakeLists.txt`
- **Purpose**: Defines and configures the `tst_qabstractproxymodel` auto test.
- **Important symbols/configuration**:
  - Standalone guard: `if(NOT QT_BUILD_STANDALONE_TESTS AND NOT QT_BUILDING_QT)` with `find_package(Qt6BuildInternals ... STANDALONE_TEST)`.
  - Test target: `qt_internal_add_test(tst_qabstractproxymodel ...)`.
  - Source: `tst_qabstractproxymodel.cpp`.
  - `NO_BATCH` enabled with comment `QTBUG-121815`.
  - Test defines: `QTEST_THROW_ON_FAIL`, `QTEST_THROW_ON_SKIP` (enforces fail/skip as exceptions).
  - Linked libs: `Qt::Gui`, `Qt::TestPrivate`.
- **Dependencies**: Qt internal test macros and private test infra (`Qt::TestPrivate`), not just public QtTest.
- **Integration role**: Registers this unit test inside QtBase’s item model test suite and controls execution behavior.
- **Risks**: Reliance on private/internal test components can break when internal APIs change; `NO_BATCH` may affect CI runtime/perf.
- **Study notes**: `QTEST_THROW_ON_FAIL` is required by test source (`#error` guard), so this CMake define is mandatory.

### `sources/desktop/qtbase/tests/auto/corelib/itemmodels/qabstractproxymodel/tst_qabstractproxymodel.cpp`
- **Purpose**: Verifies default and delegated behavior of `QAbstractProxyModel` implementations, including mapping, headers, role names, drag/drop, and bindable `sourceModel` property semantics.
- **Important symbols/configuration**:
  - `tst_QAbstractProxyModel`: main `QObject` test class with many `private slots`.
  - `SubQAbstractProxyModel`: minimal concrete subclass exposing base protected/public behavior by implementing required pure virtuals with no-op/null mapping.
  - `SimpleTableReverseColumnsProxy`: proxy that reverses columns; used to validate `headerData` bounds/signal behavior.
  - `SwappingProxy`: swaps rows 2 and 3 in mapping; validates mapping/data/sibling consistency.
  - `StandardItemModelWithCustomRoleNames` + `Another...`: custom role-name providers.
  - `StandardItemModelWithCustomDragAndDrop`: custom MIME and drag/drop actions to verify proxy forwarding.
  - `verifySubSetOf(...)`: helper asserting role-name subset invariants.
  - `sourceModelBinding()`: uses `QTestPrivate::testReadWritePropertyBasics` for property binding/read-write semantics.
  - Hard requirement: `#ifndef QTEST_THROW_ON_FAIL #error ...` ties to CMake defines.
- **Dependencies**:
  - Qt Test framework (`QTest`, `QSignalSpy`, `QTRY_COMPARE`).
  - Qt model/view classes (`QAbstractProxyModel`, `QStandardItemModel`, `QItemSelection`, `QModelIndex`).
  - Private helper: `QtTest/private/qpropertytesthelper_p.h`.
  - Utility: `qScopeGuard`.
- **Integration role**: Acts as regression coverage for `QAbstractProxyModel` base behavior and proxy chaining assumptions in QtCore item models.
- **Risks / notable observations**:
  - `SwappingProxy::columnCount()` returns `sourceModel()->rowCount()` (likely intentional simplification or latent defect risk if non-square models are used); current test uses 4x2 and only accesses columns 0..1, so issue is masked.
  - `SimpleTableReverseColumnsProxy::index()` uses `qFatal("error")` for invalid indices, making failures abrupt (good for invariant enforcement, harsher diagnostics).
  - Tests primarily cover flat/table-like models; tree/hierarchical behavior largely untested here.
  - Use of private Qt test API (`QTestPrivate`) increases maintenance fragility across Qt internals.
- **Study notes**:
  - Good reference for expected proxy forwarding behavior: `roleNames()`, `mimeTypes()`, `supportedDragActions()`, `supportedDropActions()`.
  - `headerDataInBounds()` is key for understanding signal emission boundaries when source row count transitions between empty/non-empty states.
  - `sourceModel` is treated as property/binding surface, not just setter/getter API; relevant for Qt property binding correctness.

