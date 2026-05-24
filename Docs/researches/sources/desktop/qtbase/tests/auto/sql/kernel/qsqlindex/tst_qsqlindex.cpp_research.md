# Research: sources/desktop/qtbase/tests/auto/sql/kernel/qsqlindex/tst_qsqlindex.cpp

Source group: `group-016469-5da8ac960076`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/desktop/qtbase/tests/auto/sql/kernel/qsqlindex/CMakeLists.txt`

**Purpose**
- Declares the `tst_qsqlindex` auto test target for Qt SQL kernel tests.
- Supports both in-tree Qt builds and standalone test builds.

**Important symbols/configuration**
- Conditional bootstrap:
  - `if(NOT QT_BUILD_STANDALONE_TESTS AND NOT QT_BUILDING_QT)` sets `cmake_minimum_required`, `project(...)`, and `find_package(Qt6BuildInternals ... STANDALONE_TEST)`.
- Test target:
  - `qt_internal_add_test(tst_qsqlindex ...)`
  - `SOURCES`: `tst_qsqlindex.cpp`
  - `LIBRARIES`: `Qt::CorePrivate`, `Qt::Sql`, `Qt::SqlPrivate`

**Dependencies**
- Build-time: Qt internal CMake API (`qt_internal_add_test`), `Qt6BuildInternals` for standalone mode.
- Link-time: public SQL API (`Qt::Sql`) plus private Qt internals (`CorePrivate`, `SqlPrivate`).

**Integration role**
- Integrates this test into Qt’s auto-test infrastructure with access to private SQL internals, indicating low-level behavioral coverage.

**Risks**
- Reliance on private libraries can make the test sensitive to internal refactors.
- Standalone/in-tree branching can fail if build flags are mis-set in external environments.

**Study notes**
- This file is minimal and purely wiring; actual behavioral intent is in `tst_qsqlindex.cpp`.

---

## FILE: `sources/desktop/qtbase/tests/auto/sql/kernel/qsqlindex/tst_qsqlindex.cpp`

**Purpose**
- Verifies core `QSqlIndex` semantics: construction/copy/move, assignment/copy/move, metadata setters/getters, field append order flags, and bounds behavior for descending flags.

**Important symbols/configuration**
- Test class: `tst_QSqlIndex : public QObject` with slots:
  - `construction_data`, `construction`
  - `assignment_data`, `assignment`
  - `basicFunctions`
- Data-driven tests via `QTest::addColumn`/`QTest::newRow` and `QFETCH`.
- Entry point: `QTEST_MAIN(tst_QSqlIndex)`.
- Key API under test:
  - `QSqlIndex(cursorName, name)`, copy/move ctor and assignment
  - `cursorName()`, `setCursorName()`
  - `name()`, `setName()`
  - `append(QSqlField, descending)`
  - `isDescending(i)`, `setDescending(i, bool)`
  - `count()`, `field(i)`

**Dependencies**
- Qt Test: `<QTest>`
- Qt SQL: `<QtSql/QtSql>` (`QSqlIndex`, `QSqlField`)
- Qt Core types: `QString` literals (`Qt::StringLiterals`), `QMetaType`
- Includes `../qsqldatabase/tst_databases.h` (not used directly in shown code; likely shared test infra include pattern).
- `<QDateTime>`, `<QTimeZone>`, `<numeric>` and global `QString qtest;` appear unused in this snippet.

**Integration role**
- Acts as a focused unit/auto test for `QSqlIndex` behavior in Qt SQL kernel layer.
- Complements broader SQL test suite by checking index-object correctness independent of live DB operations.

**Risks**
- Out-of-range behavior (`setDescending(2, true)` with count 2) is asserted only indirectly (`count()` unchanged); no explicit check for warning/error contract.
- Typos in fixture strings (`"cusorName"`) are consistent internally, so tests pass but readability suffers.
- Unused includes/globals can hide dead code and reduce clarity for future maintenance.

**Study notes**
- Move semantics are exercised in both ctor and assignment test data.
- `basicFunctions()` also verifies that descending flags are per-field and mutable after append.
- Good candidate for cleanup-only follow-up: remove unused includes/global if not required by shared test macros.

