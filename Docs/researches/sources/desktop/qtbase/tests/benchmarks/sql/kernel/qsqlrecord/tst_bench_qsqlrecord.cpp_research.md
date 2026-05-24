# Research: sources/desktop/qtbase/tests/benchmarks/sql/kernel/qsqlrecord/tst_bench_qsqlrecord.cpp

Source group: `group-017008-da8e43c4a527`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE: `sources/desktop/qtbase/tests/benchmarks/sql/kernel/qsqlrecord/CMakeLists.txt`

**Purpose**
- Declares a Qt benchmark test binary `tst_bench_qsqlrecord` for SQL record-related performance tests.

**Important symbols / configuration**
- `qt_internal_add_benchmark(...)`: Qt internal CMake helper to register a benchmark executable.
- `SOURCES`: `tst_bench_qsqlrecord.cpp`.
- `LIBRARIES`: links `Qt::CorePrivate`, `Qt::Sql`, `Qt::SqlPrivate`, `Qt::Test`.

**Dependencies**
- Public/private Qt SQL internals (`Qt::SqlPrivate`, `Qt::CorePrivate`) indicate benchmark reaches beyond strict public API behavior.
- `Qt::Test` provides `QBENCHMARK` and test harness integration.

**Integration role**
- Part of `qtbase/tests/benchmarks/sql/kernel/qsqlrecord`, integrated into Qt’s benchmark suite for SQL kernel performance tracking.

**Risks**
- Reliance on private Qt libs can make benchmark sensitive to internal refactors.
- Build/run behavior depends on available SQL drivers at runtime (handled in test code, not in CMake).

**Study notes**
- This file is purely build wiring; runtime behavior and dataset setup are entirely in the `.cpp`.

---

### FILE: `sources/desktop/qtbase/tests/benchmarks/sql/kernel/qsqlrecord/tst_bench_qsqlrecord.cpp`

**Purpose**
- Benchmarks `QSqlRecord`-related query access patterns:
- Full-record retrieval via `qry.record()`.
- Field lookup by name (`qry.value("r")`) vs by index (`qry.value(0)`), PostgreSQL-specific.

**Important symbols / configuration**
- Test class: `tst_QSqlRecord : QObject` with `Q_OBJECT`.
- Lifecycle slots:
- `initTestCase()` opens DBs through `tst_Databases`.
- `cleanupTestCase()` closes DBs.
- Data setup:
- `generic_data(const QString &engine = QString())` calls `dbs.fillTestTable(engine)`, skips if driver unavailable.
- Bench cases:
- `benchmarkRecord_data()` / `benchmarkRecord()` for generic engine set.
- `benchFieldName_data()` / `benchFieldName()` restricted to `"QPSQL"`.
- `benchFieldIndex_data()` / `benchFieldIndex()` restricted to `"QPSQL"`.
- SQL workload specifics:
- `benchmarkRecord`: creates temp-like table via `TableScope`, inserts 500 rows, loops `qry.next(); qry.record();`.
- `benchFieldName` and `benchFieldIndex`: `SELECT GENERATE_SERIES(1,5000) AS r`.
- Benchmark macro: `QBENCHMARK { ... }`, with `qry.seek(0)` reset each iteration.

**Dependencies**
- Qt test and SQL modules: `<QTest>`, `<QtSql/QtSql>`.
- Shared SQL test infra from `../../../../auto/sql/kernel/qsqldatabase/tst_databases.h`:
- `tst_Databases`, `CHECK_DATABASE`, `QVERIFY_SQL`, likely `TableScope`.
- PostgreSQL function dependency: `GENERATE_SERIES` requires Postgres backend.

**Integration role**
- Reuses existing auto-test database abstraction to benchmark consistently across configured drivers.
- Provides regression/perf signal for record extraction and column access cost differences in Qt SQL layer.

**Risks**
- Results are backend- and driver-dependent; `benchmarkRecord` may vary significantly by DB.
- `qry.seek(0)` assumes scrollable cursor behavior; some drivers may emulate/limit this.
- Setup cost is substantial (comment notes 600 rows made setup ~5 minutes); benchmark validity can be affected by setup/runtime overhead.
- Name-lookup benchmark is PostgreSQL-only, limiting cross-driver comparability.

**Study notes**
- Clear A/B microbenchmark: string-based column lookup vs positional index.
- `TableScope` suggests automatic cleanup of created tables; useful pattern for isolating benchmark artifacts.
- Skip logic prevents false failures in builds without DB drivers.

