# Research: sources/desktop/qtbase/tests/auto/sql/kernel/qsql/CMakeLists.txt

Source group: `group-016463-48d86d5e28c4`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/desktop/qtbase/tests/auto/sql/kernel/qsql/.gitignore`
- **Purpose**: Ignores the built test binary `tst_qsql` in this test directory.
- **Important symbols/config**: Single ignore entry `tst_qsql`.
- **Dependencies**: None at code level; relies on Git ignore behavior.
- **Integration role**: Keeps local/build artifacts out of version control for this Qt SQL auto-test target.
- **Risks**: Low. If build output name changes, stale artifacts might stop being ignored.
- **Study notes**: Confirms expected test executable name used by the local build flow.

### `sources/desktop/qtbase/tests/auto/sql/kernel/qsql/CMakeLists.txt`
- **Purpose**: Declares and wires the `tst_qsql` auto-test target.
- **Important symbols/config**:
  - Conditional standalone bootstrap:
    - `if(NOT QT_BUILD_STANDALONE_TESTS AND NOT QT_BUILDING_QT)`  
    - sets `cmake_minimum_required(3.16)`, `project(...)`, `find_package(Qt6BuildInternals ... STANDALONE_TEST)`.
  - Test target:
    - `qt_internal_add_test(tst_qsql ...)`
    - source: `tst_qsql.cpp`
    - linked libs: `Qt::CorePrivate`, `Qt::SqlPrivate`.
- **Dependencies**: Qt internal CMake API (`qt_internal_add_test`), Qt private modules/libraries.
- **Integration role**: Makes this test runnable both inside Qt’s superbuild and as a standalone test setup.
- **Risks**:
  - Uses private Qt libs (`CorePrivate`, `SqlPrivate`), which are less stable than public APIs.
  - Build behavior depends on Qt build mode flags.
- **Study notes**: Useful example of Qt test dual-mode CMake wiring (in-tree vs standalone).

### `sources/desktop/qtbase/tests/auto/sql/kernel/qsql/tst_qsql.cpp`
- **Purpose**: Regression/behavior tests for core `QSqlDatabase` lifecycle, driver registration, error-state recovery, and limited cross-connection behavior.
- **Important symbols/config**:
  - Test class: `tst_QSql : QObject` with slots:
    - `open`, `openInvalid`, `registerSqlDriver`, `openErrorRecovery`, `concurrentAccess`, `basicDriverTest`.
  - Harness macros: `QVERIFY`, `QCOMPARE`, plus SQL-specific helpers (`QVERIFY_SQL`, `QFAIL_SQL`, `CHECK_DATABASE`) from included test support.
  - Entry point: `QTEST_APPLESS_MAIN(tst_QSql)`.
  - Repeated local `QCoreApplication` creation in several tests to validate cleanup/static-state behavior.
  - Custom driver registration:
    - `QSqlDatabase::registerSqlDriver("QSQLTESTDRIVER", new QSqlDriverCreator<QSqlNullDriver>)`.
- **Dependencies**:
  - Qt modules: `QTest`, `QtCore`, `QtSql`.
  - Private header: `private/qsqlnulldriver_p.h`.
  - External test helper: `../qsqldatabase/tst_databases.h` (`tst_Databases`, DB discovery/open helpers, DB-type checks).
- **Integration role**:
  - Sits in QtBase SQL kernel auto-tests.
  - Exercises behavior across available installed DB drivers and skips/degrades when unavailable.
  - Validates correctness of open/close transitions and `isOpenError()` semantics after failures.
- **Risks**:
  - Environment-sensitive: outcomes depend on installed/configured DB backends.
  - Non-determinism risk from external DB availability/credentials/network/server policy.
  - Uses fixed bogus credentials for negative-path testing; some permissive servers cause skips.
  - MS Access is explicitly excluded in `concurrentAccess`, indicating backend-specific incompatibility.
- **Study notes**:
  - Good reference for testing DB-driver-agnostic behavior while tolerating missing infrastructure.
  - `basicDriverTest` is intentionally minimal and schema-assumptive (`qtest_basictest` with `id`,`name`), primarily for limited-capability drivers.
  - Verifies that a failed `open()` transitions to `isOpenError()`, and successful reopen clears error state.

