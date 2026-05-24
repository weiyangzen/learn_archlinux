# Research: sources/desktop/qtbase/tests/auto/sql/models/qsqlrelationaldelegate/tst_qsqlrelationaldelegate.cpp

Source group: `group-016477-93e41a389924`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE: `sources/desktop/qtbase/tests/auto/sql/models/qsqlrelationaldelegate/CMakeLists.txt`

- **Purpose**: Declares and wires the `tst_qsqlrelationaldelegate` Qt auto-test target.
- **Important configuration/symbols**:
  - Conditional standalone bootstrap:
    - `if(NOT QT_BUILD_STANDALONE_TESTS AND NOT QT_BUILDING_QT)` then sets `cmake_minimum_required(3.16)`, `project(...)`, and `find_package(Qt6BuildInternals ... STANDALONE_TEST)`.
  - Test target:
    - `qt_internal_add_test(tst_qsqlrelationaldelegate ...)`
    - Source: `tst_qsqlrelationaldelegate.cpp`
    - Linked libs: `Qt::CorePrivate`, `Qt::Sql`, `Qt::SqlPrivate`, `Qt::Widgets`
- **Dependencies**: Qt internal test infrastructure + SQL and Widgets modules, including private APIs (`CorePrivate`, `SqlPrivate`).
- **Integration role**: Registers this test within QtBase’s SQL/model test suite so it runs in both in-tree and standalone test modes.
- **Risks**:
  - Uses private Qt libraries, so internal API changes can break build/tests.
  - Standalone/in-tree path split can hide configuration mismatches if not tested both ways.
- **Study notes**:
  - This test is GUI + SQL-backed; CI must provide GUI-capable test execution and DB driver coverage to get meaningful results.

---

### FILE: `sources/desktop/qtbase/tests/auto/sql/models/qsqlrelationaldelegate/tst_qsqlrelationaldelegate.cpp`

- **Purpose**: Verifies that `QSqlRelationalDelegate` creates a combo-box editor for relation fields, allows user selection, and persists mapped foreign-key changes correctly.
- **Important symbols/configuration**:
  - Test class: `tst_QSqlRelationalDelegate : QObject`
  - Lifecycle slots: `initTestCase_data`, `initTestCase`, `cleanupTestCase`, `init`, `cleanup`
  - Core test: `comboBoxEditor()`
  - DB fixture helpers:
    - `recreateTestTables(QSqlDatabase)` creates `reltest1`/`reltest2` and seed rows
    - `dropTestTables(QSqlDatabase)` via `tst_Databases::safeDropTables`
  - Cross-DB handling:
    - Interbase: `SET DIALECT 3`
    - MSSQL: ANSI defaults + implicit transactions off
    - PostgreSQL: suppress noisy client messages
  - Model/delegate setup:
    - `QSqlRelationalTableModel` with `OnManualSubmit`
    - Relations on columns `2` and `3` to `reltest2(id -> title_key)`
    - `QSqlRelationalDelegate` installed on `QTableView`
  - UI interaction path:
    - Activates window, edits cell, finds `QComboBox`, keyboard-selects next item, tabs out, `submitAll()`, then SQL-verifies DB value changed to `"2"` for row `id=1`.
- **Dependencies**:
  - Qt Test (`QTest`)
  - Qt SQL (`QSqlDatabase`, `QSqlQuery`, `QSqlRelationalTableModel`, `QSqlRelation`, driver escaping)
  - Qt Widgets (`QTableView`, `QComboBox`)
  - Shared SQL test infra from `../../kernel/qsqldatabase/tst_databases.h` (macros/utilities like `QVERIFY_SQL`, `CHECK_DATABASE`, `qTableName`, `tst_Databases`).
- **Integration role**: Serves as an interaction-level regression test between SQL relational models and delegate-based editors in Qt Widgets, across multiple database backends.
- **Risks**:
  - Potential flakiness from GUI focus/activation (`qWaitForWindowActive`) and key-event timing.
  - Backend-specific SQL behavior may vary despite identifier escaping and setup commands.
  - Assertion expects string `"2"` from query result; type/string conversions can differ by driver.
  - Only one interaction path is covered (single row/column path, keyboard flow, manual submit).
- **Study notes**:
  - The test validates both presentation mapping (`"herr"`/`"mister"`) and stored FK integrity.
  - `setRelation` on two columns indicates coverage for multiple relational columns, but only column 2 is actively edited/asserted.
  - `QFETCH_GLOBAL(QString, dbName)` implies DB parameterization is provided by shared test infra, not in this file.

