# Research: sources/desktop/qtbase/tests/auto/sql/kernel/qsqldatabase/tst_qsqldatabase.cpp

Source group: `group-016464-7abb4c20c750`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/desktop/qtbase/tests/auto/sql/kernel/qsqldatabase/.gitignore`
- Purpose: Ignores the built test executable `tst_qsqldatabase` in this test directory.
- Important symbols/configuration: Single ignore entry `tst_qsqldatabase`.
- Dependencies: Depends on local build naming convention matching the target name.
- Integration role: Keeps generated binaries out of VCS for this specific auto-test.
- Risks: If binary name changes, stale artifacts may be tracked unless `.gitignore` is updated.
- Study notes: Confirm build output naming in multi-config generators (debug/release suffixes may differ).

## FILE: `sources/desktop/qtbase/tests/auto/sql/kernel/qsqldatabase/CMakeLists.txt`
- Purpose: Defines the `tst_qsqldatabase` Qt auto-test target.
- Important symbols/configuration:
  - Standalone test bootstrap guard: `if(NOT QT_BUILD_STANDALONE_TESTS AND NOT QT_BUILDING_QT)`.
  - Uses `qt_internal_add_test(tst_qsqldatabase ...)`.
  - Sources: `tst_qsqldatabase.cpp`.
  - Linked libs: `Qt::CorePrivate`, `Qt::Sql`, `Qt::SqlPrivate`.
- Dependencies: Qt test infrastructure (`Qt6BuildInternals`, internal test macros), Qt SQL module and private APIs.
- Integration role: Entry point for building/running SQL kernel database behavior tests across drivers.
- Risks: Private API linkage (`CorePrivate`, `SqlPrivate`) can be fragile across refactors.
- Study notes: Check how this target is wired into broader `tests/auto/sql` CI matrix and driver availability.

## FILE: `sources/desktop/qtbase/tests/auto/sql/kernel/qsqldatabase/tst_databases.h`
- Purpose: Shared test utility layer for SQL-driver test setup, DB lifecycle, cleanup, type mapping, and error formatting.
- Important symbols/configuration:
  - Macros: `CHECK_DATABASE`, `QVERIFY_SQL`, `QFAIL_SQL`, `DBMS_SPECIFIC`.
  - `qTableName(...)`: deterministic per-host/per-source unique table name generation with identifier-length truncation.
  - `tst_Databases`:
    - Connection registry (`dbNames`, `counter`).
    - `addDbs()` parses `QT_TEST_DATABASES_FILE` or `testdbs.json` (`entries` array).
    - Always provisions a temp-file SQLite DB (`QTemporaryDir`) when possible.
    - `open()/close()` handles connect attempts and drops unavailable servers.
    - Cross-DB helpers: `safeDropTables`, `safeDropViews`, DB-type-specific type name helpers (`blobTypeName`, datetime/time/date/autofield), error formatting, Oracle/Interbase version probing.
  - RAII helpers: `TableScope` and `ProcScope` for setup/teardown of tables/procedures.
- Dependencies: QtTest, QtSql classes, QtCore JSON/regex/temp-dir/version utilities.
- Integration role: Foundational harness used by `tst_qsqldatabase.cpp` to run one suite across heterogeneous backends.
- Risks:
  - Behavior depends heavily on external DB config and server state.
  - Some DB-specific logic is heuristic (e.g., Access detection via connection string substring).
  - `safeDrop*` may still fail under permission/schema edge cases.
- Study notes: Key file for understanding portability strategy and how flaky external dependencies are isolated/skipped.

## FILE: `sources/desktop/qtbase/tests/auto/sql/kernel/qsqldatabase/tst_qsqldatabase.cpp`
- Purpose: Main QtTest suite validating `QSqlDatabase`/`QSqlDriver` behavior across generic and backend-specific scenarios.
- Important symbols/configuration:
  - Test class: `tst_QSqlDatabase` with `initTestCase/cleanupTestCase` using `tst_Databases`.
  - Data provisioning: `generic_data(engine)` routes tests per available driver prefix.
  - Core lifecycle helpers: `createTestTables`, `dropTestTables`, `populateTestTables`.
  - Field metadata test model: `FieldDef`, `createFieldTable`, `testRecord`, `commonFieldTest`.
  - Broad test groups:
    - Generic API behavior: open/close, table listing, transactions, precision policy, clone/move/thread behavior, connection names.
    - SQL semantics/edge cases: NULL handling in generated SQL, identifier escaping, whitespace/case sensitivity.
    - Driver-specific coverage: PostgreSQL, MySQL, ODBC/SQL Server/Access, Oracle, SQLite, Interbase/Firebird, DB2.
    - Notifications: `QSqlDriver::notification` via `QSignalSpy` for Interbase/PostgreSQL/SQLite flows.
    - Regression-oriented tests labeled by old task IDs and bug references.
- Dependencies: QtTest (`QTEST_MAIN`, data-driven tests, `QSKIP/QEXPECT_FAIL/QTRY_COMPARE`), Qt SQL APIs, helper header `tst_databases.h`.
- Integration role: High-value compatibility/regression suite guarding SQL abstraction behavior under many DBMS quirks.
- Risks:
  - External-integration flakiness (network DBs, permissions, server versions, feature toggles).
  - Time/date/timezone expectations may be environment-sensitive (`QDate::currentDate`, timezone conversions).
  - Some tests intentionally carry known failures/limitations (`QEXPECT_FAIL`) and backend caveats.
  - Large monolithic test file increases maintenance overhead and coupling.
- Study notes:
  - Start from `initTestCase` and `generic_data` to understand run matrix.
  - Track DBMS branches via `tst_Databases::getDatabaseType`.
  - Focus on portability hotspots: escaping, precision policy, transaction semantics, thread ownership, notification delivery.

