# Research: sources/desktop/qtbase/tests/benchmarks/sql/kernel/qsqlquery/CMakeLists.txt

Source group: `group-017007-0d7447fa0d3f`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/desktop/qtbase/tests/benchmarks/sql/kernel/qsqlquery/CMakeLists.txt`
**Purpose**
- Defines a Qt benchmark executable target: `tst_bench_qsqlquery`.

**Important configuration**
- Uses `qt_internal_add_benchmark(...)`, so this is wired into Qt’s benchmark/test infrastructure (not a normal app target).
- Source set is minimal: `main.cpp`.
- Linked libraries:
  - `Qt::CorePrivate`
  - `Qt::Sql`
  - `Qt::SqlPrivate`
  - `Qt::Test`

**Dependencies and integration role**
- Depends on Qt SQL module plus private APIs (`CorePrivate`, `SqlPrivate`), indicating this benchmark is internal-facing.
- Integrates into QtBase benchmark suite under SQL/kernel/qsqlquery.

**Risks / notes**
- Use of private Qt libs can increase maintenance sensitivity across internal refactors.
- Build/test availability depends on SQL module and driver support in the Qt configuration.

**Study notes**
- Entry point for understanding benchmark wiring is this target macro + linked private/public Qt modules.

---

### `sources/desktop/qtbase/tests/benchmarks/sql/kernel/qsqlquery/main.cpp`
**Purpose**
- Implements SQL query microbenchmarks for Qt Test (`QBENCHMARK`) across available DB backends:
  - insert benchmark (`benchmark`)
  - prepared select benchmark (`benchmarkSelectPrepared`)

**Important symbols and behavior**
- Test class: `tst_QSqlQuery : QObject`.
- Lifecycle:
  - `initTestCase()` opens database set via `dbs.open()`.
  - `cleanupTestCase()` closes via `dbs.close()`.
- Data setup:
  - `benchmark_data()` / `benchmarkSelectPrepared_data()` call `generic_data()`.
  - `generic_data()` uses `dbs.fillTestTable(engine)` and skips when no suitable drivers exist.
- Bench functions:
  - `benchmark()` creates a table and repeatedly inserts one row per iteration; row id increments via `i`.
  - `benchmarkSelectPrepared()` creates/fills table (`NUM_ROWS=1000`), prepares `SELECT id ...`, then each iteration executes, scans all rows, and verifies sum.
- Key helper macros/types come from included shared test infra (`tst_databases.h`):
  - `CHECK_DATABASE`
  - `QVERIFY_SQL`
  - `TableScope`

**Dependencies**
- Qt Test and Qt SQL headers (`<QTest>`, `<QtSql/QtSql>`).
- Shared SQL test utilities via relative include:
  - `../../../../auto/sql/kernel/qsqldatabase/tst_databases.h`

**Integration role**
- Acts as benchmark coverage for `QSqlQuery` behavior/perf in Qt’s SQL benchmark tree.
- Reuses common database matrix management (`tst_Databases`) to run against configured backends.

**Risks / caveats**
- Results are backend-dependent (driver capabilities, SQL dialect/perf characteristics).
- `benchmark()` continuously grows table during timing loop; later iterations may measure larger-index/table effects, not constant-cost inserts.
- `benchmarkSelectPrepared()` benchmark includes both `exec()` and row materialization (`q.next()/value()`), so it measures end-to-end select+fetch, not prepare-only overhead.
- SQL text is constructed dynamically; acceptable in benchmark context but not parameterized insert style here.

**Study notes**
- To interpret performance, separate concerns: query execution cost vs fetch/parsing cost vs backend storage growth effects.
- Cross-file dependency on `tst_databases.h` is central for understanding dataset/connection setup and SQL-checking macros.

