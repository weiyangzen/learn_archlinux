# Research: sources/desktop/qtbase/tests/auto/sql/models/qsqlrelationaltablemodel/tst_qsqlrelationaltablemodel.cpp

Source group: `group-016478-45b5bbeade53`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/desktop/qtbase/tests/auto/sql/models/qsqlrelationaltablemodel/.gitignore`
- **Purpose**: Ignores the built test executable `tst_qsqlrelationaltablemodel` in this test directory.
- **Important config**: Single entry, no patterns/wildcards.
- **Integration role**: Keeps local/build artifacts out of source control for this specific auto-test target.
- **Risks**: If build output name changes, ignore rule may become stale.
- **Study notes**: Confirms expected test binary name used by build scripts.

### `sources/desktop/qtbase/tests/auto/sql/models/qsqlrelationaltablemodel/CMakeLists.txt`
- **Purpose**: Defines the Qt auto-test target for `QSqlRelationalTableModel`.
- **Important symbols/configuration**:
  - Standalone guard for external test builds:
    - `if(NOT QT_BUILD_STANDALONE_TESTS AND NOT QT_BUILDING_QT) ... find_package(Qt6BuildInternals ... STANDALONE_TEST)`
  - Test target: `qt_internal_add_test(tst_qsqlrelationaltablemodel ...)`
  - Source: `tst_qsqlrelationaltablemodel.cpp`
  - Linked libs: `Qt::CorePrivate`, `Qt::Sql`, `Qt::SqlPrivate`
- **Dependencies**: Qt build internals and SQL/private Qt modules.
- **Integration role**: Hooks this test into Qt’s auto-test infrastructure and ensures private API availability.
- **Risks**: Private module coupling (`CorePrivate`, `SqlPrivate`) can break with internal API changes.
- **Study notes**: Useful for understanding why this test can assert internal SQL-model behavior unavailable to public-only tests.

### `sources/desktop/qtbase/tests/auto/sql/models/qsqlrelationaltablemodel/tst_qsqlrelationaltablemodel.cpp`
- **Purpose**: Cross-database regression/behavior test suite for `QSqlRelationalTableModel`, covering relation mapping, editing, sorting/filtering, quoting/escaping, schema/casing edge cases, and historical bug fixes.
- **Important symbols/configuration**:
  - Test class: `tst_QSqlRelationalTableModel` with lifecycle hooks (`initTestCase*`, `cleanupTestCase`, etc.).
  - DB harness: `tst_Databases dbs;` and macros/helpers from `tst_databases.h` (`QVERIFY_SQL`, `CHECK_DATABASE`, `qTableName`, `safeDropTables`).
  - Core helpers:
    - `fixupTableNamesForDb`, `recreateTestTables`, `dropTestTables`
    - `escapeTableName`, `escapeFieldName` (DB-specific case/identifier behavior)
  - Key behavior axes tested:
    - Join modes: `InnerJoin` vs `LeftJoin`
    - Edit strategies: `OnRowChange`, `OnFieldChange`, `OnManualSubmit`
    - Relation setup/clearing: `setRelation`, `relationModel`, `setMultipleRelations`
    - Insert/update paths: `setData`, `insertRecord`, `setRecord`, `insertWithStrategies`
    - Structural/query ops: `removeColumn(s)`, `filter`, `sort`, `revert*`
    - Edge cases: duplicate display field names, invalid relation keys, whitespace identifiers, escaped identifiers/table names, first-column relation, PostgreSQL schema-qualified relations.
- **Dependencies**:
  - Qt Test + Qt SQL stack (`QSqlRelationalTableModel`, `QSqlRelation`, `QSqlRecord`, `QSqlField`, `QSqlDriver`, `QSqlQuery`).
  - Multiple backend-specific behaviors (PostgreSQL, Sybase, Oracle, DB2, Interbase, MSSQL, MimerSQL, SQLite) via `DbmsType` branches.
- **Integration role**:
  - Acts as a compatibility contract for SQL relational model behavior across supported drivers.
  - Encodes regressions (e.g., QTBUG references) to prevent reintroduction.
  - Verifies UI-facing display-value mapping and persistence semantics under different SQL backends.
- **Risks / fragility points**:
  - Backend variance in NULL sort ordering and identifier casing can cause subtle expectation drift.
  - Heavy dependence on DB driver capabilities/configuration; unavailable drivers skip coverage.
  - Aliasing/identifier-length truncation logic (`maximumIdentifierLength`) can be backend-sensitive.
  - Shared mutable fixture tables mean ordering/cleanup correctness is critical to avoid inter-test contamination.
- **Study notes**:
  - Best entry points for behavior understanding: `data()`, `setData()`, `sort()`, `revert()`, `escapedRelations()`, `whiteSpaceInIdentifiers()`.
  - For bug-history context, inspect tests with explicit comments: duplicate field names, first-column relation, PostgreSQL schema case.
  - Use DB-type branches to map which semantics are guaranteed globally vs driver-specific.

