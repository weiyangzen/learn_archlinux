# Research: sources/desktop/qtbase/tests/auto/sql/models/qsqlquerymodel/tst_qsqlquerymodel.cpp

Source group: `group-016476-dec2d12690d6`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE: `sources/desktop/qtbase/tests/auto/sql/models/qsqlquerymodel/.gitignore`
- **Purpose**: Ignores the built test binary `tst_qsqlquerymodel` in this test directory.
- **Important symbols/config**: Single ignore entry: `tst_qsqlquerymodel`.
- **Dependencies**: None (Git ignore behavior only).
- **Integration role**: Keeps repository clean when building/running this auto test locally.
- **Risks**: Low; if binary naming changes, stale artifacts may stop being ignored.
- **Study notes**: Confirms expected test target name used by build config.

### FILE: `sources/desktop/qtbase/tests/auto/sql/models/qsqlquerymodel/CMakeLists.txt`
- **Purpose**: Defines build/test target for the `QSqlQueryModel` auto test.
- **Important symbols/config**:
  - Standalone test bootstrap guard:
    - `if(NOT QT_BUILD_STANDALONE_TESTS AND NOT QT_BUILDING_QT)` + `find_package(Qt6BuildInternals ... STANDALONE_TEST)`.
  - Test target:
    - `qt_internal_add_test(tst_qsqlquerymodel ...)`.
  - Source list:
    - `tst_qsqlquerymodel.cpp`.
  - Linked libs:
    - `Qt::CorePrivate`, `Qt::Gui`, `Qt::Sql`, `Qt::SqlPrivate`, `Qt::Widgets`.
- **Dependencies**: Qt internal test infrastructure and both public/private Qt SQL/Core APIs.
- **Integration role**: Registers the test in Qt’s autotest system and ensures GUI/SQL/private API linkage needed by behavior and signal tests.
- **Risks**:
  - Private-module linkage (`CorePrivate`, `SqlPrivate`) couples test to internal API changes.
  - Standalone/in-tree build branching can fail if build flags are mis-set.
- **Study notes**: Private linkage implies tests validate internal behavior/signals, not only public API surface.

### FILE: `sources/desktop/qtbase/tests/auto/sql/models/qsqlquerymodel/tst_qsqlquerymodel.cpp`
- **Purpose**: Cross-database regression/behavior test suite for `QSqlQueryModel`, including model reset/signals, column mapping mutations, proxy/view interaction, fetch behavior, and refresh semantics.
- **Important symbols/config**:
  - Test class: `tst_QSqlQueryModel` with lifecycle hooks (`initTestCase`, `cleanupTestCase`).
  - DB harness: `tst_Databases dbs`, `CHECK_DATABASE`, `QVERIFY_SQL`, `qTableName(...)`.
  - Helper model:
    - `DBTestModel : QSqlQueryModel` exposes protected `indexInQuery` for mapping assertions.
  - Data setup helpers:
    - `dropTestTables`, `createTestTables`, `populateTestTables`.
    - Creates `test`, `test2`, `test3`, `many` and temp tables; bulk-populates `test3` (~511 rows) and `many` (~2048 rows) using doubling inserts.
  - Behavior-focused tests:
    - Structural edits: `insertColumn`, `removeColumn`.
    - Metadata/data: `record`, `setHeaderData`.
    - Incremental loading: `fetchMore`.
    - Proxy/view regression: `withSortFilterProxyModel`.
    - Signal regressions: `setQuerySignalEmission`, `setQueryWithNoRowsInResultSet`, `nestedResets`.
    - Historical bugs/tasks: `task_180617`, `task_QTBUG_4963_setHeaderDataWithProxyModel`.
    - Refresh semantics: `refresh`, `refreshWithBoundValues`.
  - Driver-specific logic:
    - Column-name case normalization for Interbase/Oracle/DB2.
    - Conditional paths based on `QSqlDriver` features (`Transactions`, `QuerySize`).
- **Dependencies**:
  - QtTest (`QTest`, `QSignalSpy`, event loop).
  - Qt SQL stack (`QSqlDatabase`, `QSqlQuery`, `QSqlRecord`, `QSqlDriver`, `QSqlQueryModel`).
  - Qt Widgets (`QTableView`) and proxy model (`QSortFilterProxyModel`).
  - Shared SQL test utilities via `../../kernel/qsqldatabase/tst_databases.h`.
- **Integration role**:
  - Validates `QSqlQueryModel` consistency across DB backends and driver feature variations.
  - Guards against regressions in model/view signal protocol and proxy/view fetch interactions.
  - Exercises newer API behavior (`refresh`) and edge behavior with moved queries/bound values.
- **Risks**:
  - Backend variability: SQL dialect differences (`SELECT TOP 0`) and feature differences can cause conditional behavior/skip patterns.
  - Timing/event sensitivity: `withSortFilterProxyModel` depends on event loop and lazy fetching.
  - Large fixture population may increase runtime and flakiness on slow DB environments.
  - `refreshWithBoundValues` documents surprising behavior (bound values not preserved after refresh), potential API pitfall.
- **Study notes**:
  - Read as a regression history: test names/comments map directly to bug/task IDs and expected invariants.
  - `indexInQuery` checks are central for understanding virtual/inserted column mapping.
  - `QuerySize` feature gate explains why fetch/path differs significantly by driver.
  - Refresh tests are useful for clarifying practical contract of `QSqlQueryModel::refresh()` with plain vs prepared/bound queries.

