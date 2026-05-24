# Research: sources/desktop/qtbase/tests/auto/sql/kernel/qsqlquery/tst_qsqlquery.cpp

Source group: `group-016470-6f568bb27c5a`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/desktop/qtbase/tests/auto/sql/kernel/qsqlquery/.gitignore`
- **Purpose:** Ignores the built test executable `tst_qsqlquery`.
- **Integration role:** Keeps build artifacts from this test target out of version control.
- **Risk:** Minimal; only relevant if executable name changes and ignore rule becomes stale.
- **Study note:** Confirms the canonical test binary name used by the CMake target.

## FILE: `sources/desktop/qtbase/tests/auto/sql/kernel/qsqlquery/CMakeLists.txt`
- **Purpose:** Defines and wires the `tst_qsqlquery` auto-test target.
- **Important configuration/symbols:**
- `qt_internal_add_test(tst_qsqlquery ...)`
- Source: `tst_qsqlquery.cpp`
- Linked libs: `Qt::CorePrivate`, `Qt::Sql`, `Qt::SqlPrivate`
- Standalone guard:
- If not building inside full Qt (`NOT QT_BUILD_STANDALONE_TESTS AND NOT QT_BUILDING_QT`), it bootstraps with `Qt6BuildInternals` and `STANDALONE_TEST`.
- **Dependencies:** Qt internal test infrastructure + SQL module/private internals.
- **Integration role:** Registers this test into Qt’s test harness for SQL kernel validation.
- **Risk:** Uses private libs (`CorePrivate`, `SqlPrivate`), so internal API churn can break build/tests.
- **Study note:** The standalone block is key for reproducing this test outside a full Qt superbuild.

## FILE: `sources/desktop/qtbase/tests/auto/sql/kernel/qsqlquery/tst_qsqlquery.cpp`
- **Purpose:** Comprehensive cross-driver regression and behavior test suite for `QSqlQuery` (navigation, binding, prepared queries, metadata, null/type handling, BLOB/CLOB, procedures, multi-result sets, edge-case bugs).
- **Important symbols/configuration:**
- Test class: `tst_QSqlQuery : QObject` with large `private slots` matrix.
- Lifecycle: `initTestCase()`, `cleanupTestCase()`, `cleanup()`.
- Driver dataset plumbing: `tst_Databases dbs`, `generic_data(engine)` for per-driver row population and conditional skips.
- Shared table naming: global `QString qtest`, built via `qTableName(...)`.
- Setup helpers: `dropTestTables`, `createTestTables`, `populateTestTables`.
- Feature/driver gating via `db.driver()->hasFeature(...)`, `tst_Databases::getDatabaseType(...)`, and many `QSKIP(...)`.
- Compile-time guards: `QT_CONFIG(timezone)`, `QT_CONFIG(regularexpression)`, `QT_REMOVAL_QT7_DEPRECATED_SINCE(6, 2)`.
- **Dependencies:**
- Qt Test (`QTest`, `QTEST_MAIN`)
- Qt SQL (`QSqlQuery`, `QSqlDatabase`, `QSqlDriver`, `QSqlRecord`, `QSqlTableModel`, etc.)
- Qt Core date/time/timezone + metatype/variant behavior
- Test support header `../qsqldatabase/tst_databases.h` (macros/utilities like `CHECK_DATABASE`, `QVERIFY_SQL`, `QFAIL_SQL`, `TableScope`, `ProcScope`, `safeDropTables`, type helpers).
- **Integration role:**
- Serves as a central compatibility/contract test for SQL backend behavior across SQLite, PostgreSQL, MySQL, Oracle, ODBC/MSSQL, DB2, Interbase/Firebird, MimerSQL, etc.
- Encodes many historical Qt bug regressions (`QTBUG_*`, `task_*`) to prevent regressions in query execution, result navigation, and type conversion.
- **Risks and fragility points:**
- Highly environment-dependent: many tests require live DB servers, specific server versions/features, stored procedure privileges, timezone support.
- Order sensitivity is explicitly documented (`prematureExec` intentionally last).
- Some assertions depend on exact warning text (`QTest::ignoreMessage`) and backend quirks; this can break on driver message changes.
- Date/time tests using current time and timezone conversions can be brittle across locales/server timezone configs.
- Cleanup/repopulation logic is complex; failures can cascade if DB state is left dirty.
- **Study notes:**
- Read in clusters, not linearly: core API semantics (`value/isValid/isActive/size/seek/forwardOnly`), binding/prepared behavior (`prepare_bind_exec`, `batchExec`, `positionalBindingEnabled`), backend-specific procedure/LOB tests, then bug regressions.
- `generic_data()` + `QFETCH(dbName)` pattern is the backbone of parameterized cross-driver execution.
- `cleanup()` repopulation policy and Oracle/ODBC recovery reopen logic explain many “why does this test reset state” details.
- Multi-result and forward-only scenarios (`nextResult`, `forwardOnlyMultipleResultSet`, `psql_forwardOnlyQueryResultsLost`) are high-value for understanding driver cursor semantics.

