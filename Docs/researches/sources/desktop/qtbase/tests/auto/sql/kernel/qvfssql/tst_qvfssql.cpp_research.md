# Research: sources/desktop/qtbase/tests/auto/sql/kernel/qvfssql/tst_qvfssql.cpp

Source group: `group-016474-e70bd8742baa`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/desktop/qtbase/tests/auto/sql/kernel/qvfssql/CMakeLists.txt`
- **Purpose**
  - Defines the `tst_qvfssql` Qt auto-test target for SQL/SQLite VFS behavior.
- **Important symbols/configuration**
  - `qt_internal_add_test(tst_qvfssql ...)` builds test from `tst_qvfssql.cpp`.
  - Links `Qt::SqlPrivate` (internal SQL APIs, not only public `Qt::Sql`).
  - `qt_internal_add_resource(... PREFIX "/ro/" FILES sample.db)` embeds `sample.db` into Qt resources as `:/ro/sample.db`.
  - Standalone guard:
    - If not building inside full Qt tree, it sets `cmake_minimum_required(3.16)`, project name, and `find_package(Qt6BuildInternals ... STANDALONE_TEST)`.
- **Dependencies**
  - Qt build internals macros (`qt_internal_add_test`, `qt_internal_add_resource`).
  - `Qt::SqlPrivate`.
- **Integration role**
  - Wires test code + fixture DB into the Qt test infrastructure so resource-based read-only DB tests are reproducible.
- **Risks**
  - Reliance on internal APIs/macros can break with Qt internal refactors.
  - Resource prefix/path mismatch would break `testRoDb()` lookup.

---

### `sources/desktop/qtbase/tests/auto/sql/kernel/qvfssql/sample.db`
- **Purpose**
  - Prebuilt SQLite fixture used for read-only VFS/resource-path test coverage.
- **Important symbols/configuration (observable from embedded schema text)**
  - SQLite file header (`SQLite format 3`).
  - Contains tables `reltest1`..`reltest5` with primary keys and simple relational columns.
  - Visible row data includes values used by assertions (e.g., `reltest1` row with `id=4`, `name=boris`, keys `2,2`).
- **Dependencies**
  - Loaded via Qt resource system (`:/ro/sample.db`) and opened through QSQLITE with Qt VFS options.
- **Integration role**
  - Deterministic static dataset for `testRoDb()` to verify open/read/query behavior without filesystem writes.
- **Risks**
  - Binary fixture is opaque in reviews/diffs; accidental corruption is hard to detect.
  - Schema/data drift can silently invalidate test assumptions unless regenerated intentionally.
- **Study notes**
  - If updating, regenerate with a scripted SQL seed + documented schema to keep fixture reproducible.

---

### `sources/desktop/qtbase/tests/auto/sql/kernel/qvfssql/tst_qvfssql.cpp`
- **Purpose**
  - Validates SQLite operation through Qt VFS in two modes:
    - resource-backed read-only DB (`testRoDb`)
    - writable temp-file DB including truncate path (`testRwDb`).
- **Important symbols/configuration**
  - `QSqlDatabase::addDatabase("QSQLITE", "ro_db"/"rw_db")` uses named connections.
  - Connect options under test:
    - `QSQLITE_USE_QT_VFS`
    - `QSQLITE_OPEN_READONLY`
  - `testRoDb()` expectations:
    - Open fails without readonly flag for resource DB.
    - Open succeeds with readonly.
    - Tables `reltest1..reltest5` exist and return rows.
    - Specific row check on `reltest1 where id=4`.
  - `testRwDb()` expectations:
    - Readonly open fails when file missing.
    - Normal open creates DB and supports writes.
    - 1000 inserts in transaction (`BEGIN`/`COMMIT`) and ordered readback.
    - `VACUUM` reduces file size after deletions (explicitly exercising VFS truncate behavior).
- **Dependencies**
  - QtTest (`QTEST_MAIN`, `QVERIFY`, `QCOMPARE`).
  - Qt SQL (`QSqlDatabase`, `QSqlQuery`).
  - Qt Core filesystem/path APIs (`QStandardPaths`, `QFile`, `QFileInfo`).
  - Shared SQL test helpers: `../qsqldatabase/tst_databases.h` (`QVERIFY_SQL` macro behavior).
- **Integration role**
  - Regression test for Qt’s SQLite VFS integration and option-handling semantics.
- **Risks**
  - Uses fixed connection names; repeated/parallel execution could conflict if cleanup changes.
  - Temp path assumptions and filesystem behavior can vary across platforms/CI sandboxes.
  - `VACUUM` size-shrink assertion may be sensitive to SQLite/page-size/platform differences.
- **Study notes**
  - Good reference for expected semantics of `QSQLITE_USE_QT_VFS` combined with readonly mode.
  - Useful pattern for testing DB I/O path correctness plus data integrity in one test flow.

