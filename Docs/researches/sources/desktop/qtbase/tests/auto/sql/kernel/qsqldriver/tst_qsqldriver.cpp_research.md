# Research: sources/desktop/qtbase/tests/auto/sql/kernel/qsqldriver/tst_qsqldriver.cpp

Source group: `group-016466-a39098fdce08`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE: `sources/desktop/qtbase/tests/auto/sql/kernel/qsqldriver/CMakeLists.txt`

**Purpose**
Defines the `tst_qsqldriver` auto-test target for Qt SQL driver behavior.

**Important symbols / configuration**
- `if(NOT QT_BUILD_STANDALONE_TESTS AND NOT QT_BUILDING_QT)`: fallback path to build this test standalone.
- `find_package(Qt6BuildInternals REQUIRED COMPONENTS STANDALONE_TEST)`: pulls Qt test build internals when outside full Qt build.
- `qt_internal_add_test(tst_qsqldriver ...)`: registers the test executable.
- Source set: `tst_qsqldriver.cpp`.
- Linked libs: `Qt::CorePrivate`, `Qt::Sql`, `Qt::SqlPrivate` (uses private Qt SQL APIs/contracts).

**Dependencies**
- CMake >= 3.16 in standalone mode.
- Qt internal CMake API (`qt_internal_add_test`) and Qt private modules.

**Integration role**
- Hooks the SQL driver kernel test into QtBase’s test suite and also supports isolated execution for local/CI standalone scenarios.

**Risks**
- Reliance on private modules (`*Private`) can break with internal API shifts.
- Standalone branch depends on `Qt6BuildInternals`; missing package blocks local standalone builds.

**Study notes**
- This file is thin glue; meaningful behavior lives in `tst_qsqldriver.cpp`.
- Build behavior differs depending on whether this is in-tree Qt build vs standalone test invocation.

---

### FILE: `sources/desktop/qtbase/tests/auto/sql/kernel/qsqldriver/tst_qsqldriver.cpp`

**Purpose**
Cross-DB regression/compatibility test for `QSqlDriver` metadata and SQL literal formatting:
- table record introspection (`record`)
- primary key discovery (`primaryIndex`)
- SQL literal rendering (`formatValue`, `formatDateTimeValue`)

**Important symbols / configuration**
- Test class: `tst_QSqlDriver : QObject` with QtTest lifecycle slots.
- Shared DB harness: `tst_Databases dbs` from `../qsqldatabase/tst_databases.h`.
- Helper: `driverSupportsDefaultValues(QSqlDriver::DbmsType)` gates default-value assertions by backend.
- Setup/teardown:
  - `initTestCase_data()` opens DB connections and skips if no drivers.
  - `recreateTestTables()` creates `relTEST1` with DB-specific type/default SQL.
  - `dropTables()` removes per-test tables, including Oracle-only `clobTable`.
- Conditional compilation: `#if QT_CONFIG(timezone)` enables timezone-sensitive datetime formatting test.
- Main execution: `QTEST_MAIN(tst_QSqlDriver)`.

**Dependencies**
- QtTest (`QTest`, `QCOMPARE`, `QFETCH_GLOBAL`, etc.).
- Qt SQL stack (`QSqlDatabase`, `QSqlDriver`, `QSqlQuery`, `QSqlRecord`, `QSqlIndex`, `QSqlField`).
- Test utility macros/helpers likely from harness: `QVERIFY_SQL`, `CHECK_DATABASE`, `qTableName`, `TableScope`, `exec`, `prepare`, `safeDropTables`, DB type helpers.
- Requires actual DB drivers and backend availability in runtime environment.

**Integration role**
- Validates backend-specific driver behavior against Qt abstraction promises.
- Encodes known backend quirks and historical regressions (e.g., QTBUG-1363, QTBUG-64427).
- Acts as compatibility safety net for changes in Qt SQL driver internals/private APIs.

**Risks**
- High backend variability: many assertions branch on DBMS/casing/ODBC behavior; fragile when server versions or drivers change.
- SQL DDL/type strings are handcrafted per backend; unsupported/new DB variants may fail unexpectedly.
- `formatValue` string comparisons can be locale/driver-format sensitive.
- Datetime test assumes second-level equality and no millisecond persistence, but timezone storage semantics differ across DBs.
- Uses global test DB state and table naming conventions; concurrency/isolation issues possible if harness naming is misconfigured.

**Study notes**
- Core theme is identifier casing + quoting correctness across DBs.
- `record()` and `primaryIndex()` explicitly test both quoted and unquoted table identifiers with case permutations.
- Oracle special coverage includes CLOB-containing table to guard primary-index introspection path.
- MariaDB/MySQL default-value quoting workaround is explicit (`'defaultVal'` de-escaping path).
- For deeper understanding, the next critical source is `tst_databases.h`/implementation, since it defines macros, connection matrix, and DB capability logic.

