# Research: sources/desktop/qtbase/tests/benchmarks/corelib/thread/qthreadstorage/tst_bench_qthreadstorage.cpp

Source group: `group-016927-745fa34645d7`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE: `sources/desktop/qtbase/tests/benchmarks/corelib/thread/qthreadstorage/CMakeLists.txt`

**Purpose**
- Declares the benchmark test binary `tst_bench_qthreadstorage` for QtBase thread/corelib benchmarking.

**Important symbols/configuration**
- `qt_internal_add_benchmark(...)`: Qt internal CMake helper for benchmark targets.
- `SOURCES`: includes only `tst_bench_qthreadstorage.cpp`.
- `LIBRARIES`: links `Qt::Test` (QTest benchmark framework).

**Dependencies**
- Build-time dependency on Qt’s internal CMake API and `Qt::Test`.

**Integration role**
- Wires this benchmark into Qt’s benchmark suite so it can run with standard QTest benchmark infrastructure.

**Risks**
- Uses internal Qt CMake API (`qt_internal_add_benchmark`), so behavior/availability is tied to Qt’s internal build system conventions.
- Minimal target definition means all behavior assumptions live in source code (no extra compile defs/options here).

**Study notes**
- Useful as a minimal pattern for adding a Qt benchmark target: one source + `Qt::Test` link.


### FILE: `sources/desktop/qtbase/tests/benchmarks/corelib/thread/qthreadstorage/tst_bench_qthreadstorage.cpp`

**Purpose**
- Benchmarks basic `QThreadStorage<T*>` operations: construction, `localData()` read, and `setLocalData()` write.

**Important symbols/configuration**
- Global storages:
  - `QThreadStorage<int *> dummy[8];`
  - `QThreadStorage<QString *> tls1;`
- Benchmark class: `tst_QThreadStorage : public QObject`.
- Lifecycle slots:
  - `init()`: primes several thread-local entries (`dummy[1..3]`, `tls1`).
  - `cleanup()`: empty.
- Benchmark cases (`private slots`):
  - `construct()`: benchmarks creating `QThreadStorage<int*>`.
  - `get()`: benchmarks `localData()` access after one `setLocalData(new int(45))`.
  - `set()`: benchmarks repeated `setLocalData(new int(count))`.
- QTest macros:
  - `QBENCHMARK` for timing loops.
  - `QVERIFY(count > 0)` to keep read path observable.
  - `QTEST_MAIN(tst_QThreadStorage)` test entry point.

**Dependencies**
- `#include <qtest.h>` for benchmark/test harness.
- `#include <QtCore>` for `QThreadStorage`, `QString`, etc.
- Implicit moc integration via `#include "tst_bench_qthreadstorage.moc"`.

**Integration role**
- Part of QtCore thread benchmark coverage; provides microbench data for thread-local storage overhead in single-thread test execution context.

**Risks**
- Raw pointer usage (`new int`, `new QString`) with repeated `setLocalData()` in benchmark loops can obscure whether measured cost includes allocation/destruction side effects.
- `cleanup()` is empty; global TLS priming in `init()` is not explicitly torn down in this file.
- `setLocalData(0)` cleanup pattern may rely on `QThreadStorage` semantics for disposal; correctness depends on Qt’s ownership behavior for pointer payloads.

**Study notes**
- Benchmark intent is operation-level cost, but allocation inside timed blocks can dominate; interpret results as combined TLS+allocation behavior unless isolated elsewhere.
- The global `dummy`/`tls1` preloading suggests warming/occupancy effects may be intentional to simulate non-empty TLS state.

