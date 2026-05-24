# Research: sources/desktop/qtbase/tests/auto/corelib/itemmodels/qidentityproxymodel/tst_qidentityproxymodel.cpp

Source group: `group-015256-39ee3731131b`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/desktop/qtbase/tests/auto/corelib/itemmodels/qidentityproxymodel/CMakeLists.txt`

- **Purpose**: Defines the `tst_qidentityproxymodel` auto-test target for Qt Core item model behavior.
- **Important configuration/symbols**:
  - Conditional standalone bootstrap:
    - `if(NOT QT_BUILD_STANDALONE_TESTS AND NOT QT_BUILDING_QT)` then sets `cmake_minimum_required(3.16)`, project, and `find_package(Qt6BuildInternals ... STANDALONE_TEST)`.
  - `qt_internal_add_test(tst_qidentityproxymodel ...)` is the key test registration macro.
  - Test sources include `tst_qidentityproxymodel.cpp` plus shared model utility `dynamictreemodel.{cpp,h}` from `tests/auto/other`.
  - Links `Qt::Gui` (test needs model/view classes from GUI module).
- **Dependencies**:
  - Qt build internals (`Qt6BuildInternals`) for standalone test mode.
  - Shared test helper model (`dynamictreemodel`) outside this folder.
- **Integration role**:
  - Wires this test into Qt’s internal auto-test framework; validates `QIdentityProxyModel` behavior during CI/regression runs.
- **Risks**:
  - Relative helper paths are fragile to tree moves/reorg.
  - Implicit dependency on `Qt::Gui` can fail if module boundaries change.
- **Study notes**:
  - If test build breaks, check standalone-vs-in-tree branch first, then verify helper path resolution and `Qt::Gui` linkage.

## FILE: `sources/desktop/qtbase/tests/auto/corelib/itemmodels/qidentityproxymodel/tst_qidentityproxymodel.cpp`

- **Purpose**: Regression and conformance tests for `QIdentityProxyModel`, verifying identity mapping, signal forwarding, move/reset/layout handling, persistent index correctness, and overridden role behavior.
- **Important symbols/configuration**:
  - `tst_QIdentityProxyModel` test fixture with slots:
    - structural ops: `insertRows`, `removeRows`, `moveRows`, `moveColumns`, `reset`
    - signal/data: `dataChanged`, `itemData`
    - persistent/layout: `persistIndexOnLayoutChange`, `createPersistentOnLayoutAboutToBeChanged` (QTBUG-93466)
    - configurability: `testSetHandleLayoutChanges`, `testSetHandleDataChanges`
    - matching roles: `matchCustomRole`
  - `verifyIdentity(...)` recursively asserts `mapFromSource/mapToSource`, row/column/parent, data/flags, and child structure invariants.
  - Local helper models/proxies:
    - `DataChangedModel` emits `dataChanged` and exposes `isSignalConnected` via `isConnected`.
    - `IdentityProxyModel` exposes protected toggles `setHandleSourceLayoutChanges` / `setHandleSourceDataChanges`.
    - `AppendStringProxy` overrides `data` + `itemData` consistency.
    - `CustomRoleProxyModel` overrides `Qt::UserRole` data for `match(...)` verification.
  - Uses `QSignalSpy` heavily to compare source vs proxy emitted signal payloads.
- **Dependencies**:
  - Qt test/model stack: `QTest`, `QAbstractItemModelTester`, `QSignalSpy`, `QStandardItemModel`, `QStringListModel`, `QTransposeProxyModel`, `QIdentityProxyModel`.
  - Shared dynamic model infra: `dynamictreemodel.h` plus command helpers (`ModelInsertCommand`, `ModelResetCommandFixed`, `ModelChangeChildrenLayoutsCommand`).
  - Logging category: `lcItemModels`.
- **Integration role**:
  - Acts as a high-sensitivity guardrail for behavior changes in `QIdentityProxyModel` internals (signal connections, layout/data propagation, persistent index remapping).
  - Covers both default pass-through semantics and subclass overrides that alter returned data.
- **Risks**:
  - Signal-order/count assertions can become brittle if framework emits additional compatible signals.
  - Tests rely on helper model command semantics from `dynamictreemodel`; helper changes may cause false failures unrelated to proxy logic.
  - `isSignalConnected`-based checks validate connection state indirectly and may be sensitive to internal connection strategy changes.
- **Study notes**:
  - For proxy regressions, start with `verifyIdentity` failures to isolate mapping vs signal problems.
  - Layout/persistent-index tests are the most subtle; prioritize these when touching layout change code paths.
  - `itemData` + `data` override consistency is explicitly tested; any custom proxy behavior should preserve that contract.

