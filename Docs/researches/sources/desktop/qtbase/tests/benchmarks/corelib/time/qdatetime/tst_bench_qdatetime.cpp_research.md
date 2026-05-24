# Research: sources/desktop/qtbase/tests/benchmarks/corelib/time/qdatetime/tst_bench_qdatetime.cpp

Source group: `group-016931-27c5030b1da5`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/desktop/qtbase/tests/benchmarks/corelib/time/qdatetime/CMakeLists.txt`

- **Purpose**: Declares the `tst_bench_qdatetime` benchmark target for QtBase’s CoreLib time/QDateTime benchmark suite.
- **Important symbols/config**:
  - `qt_internal_add_benchmark(...)`: Qt-internal CMake helper to register a benchmark executable.
  - `SOURCES`: `tst_bench_qdatetime.cpp`.
  - `LIBRARIES`: `Qt::Test`, `Qt::CorePrivate`.
- **Dependencies**:
  - Public test framework (`Qt::Test`) for `QBENCHMARK`/`QTEST_MAIN`.
  - Private Core internals (`Qt::CorePrivate`), matching use of private datetime constants in source.
- **Integration role**:
  - Build-system entry point that wires this benchmark into Qt’s benchmark test tree.
- **Risks**:
  - Dependency on `Qt::CorePrivate` means tighter coupling to Qt internals; private API changes can break build.
- **Study notes**:
  - Benchmark is intentionally internal-facing (private lib linked), not just public API timing.

---

### `sources/desktop/qtbase/tests/benchmarks/corelib/time/qdatetime/tst_bench_qdatetime.cpp`

- **Purpose**: Microbenchmark suite for `QDateTime`/`QDate`/`QTime` operations across construction, accessors, conversions, arithmetic, comparisons, current-time calls, and string parsing/formatting.
- **Important symbols/config**:
  - Test class: `tst_QDateTime : QObject`, slot-based benchmark cases.
  - Data setup helpers:
    - `decade_data()` defines Julian-day decade ranges (first decade CE, 1890s, 1950s, 2010s, 2050s).
    - `daily(start,end)` builds local-time `QDateTime` list by day.
    - `norse(start,end)` (when `QT_CONFIG(timezone)`) builds `Europe/Oslo` zone list.
  - Constants:
    - Julian anchors (`JULIAN_DAY_1970` etc.) and `MSECS_PER_DAY` from `QtPrivate::DateTimeConstants`.
  - Conditional compilation:
    - `#if QT_CONFIG(timezone)`: timezone-dependent benchmarks.
    - `#if QT_DEPRECATED_SINCE(6, 9)`: deprecated API benchmarks kept behind guards.
  - Harness macros:
    - `QBENCHMARK`, `QFETCH`, `QTest::addColumn/newRow`, `QTEST_MAIN`.
- **Dependencies**:
  - Qt Core time classes (`QDateTime`, `QDate`, `QTime`, `QTimeZone`).
  - Qt Test framework.
  - Private header `QtCore/private/qdatetime_p.h` for constants.
- **Integration role**:
  - Performance-regression signal source for datetime behavior in Qt Core.
  - Covers both generic/local-time and timezone-sensitive paths (DST/zone conversion impact via Oslo case).
- **Risks**:
  - Results are environment-sensitive (timezone DB/version, host clock behavior, CPU scaling).
  - Some loops don’t persist results strongly (temporary objects may be optimized differently across compilers despite `QBENCHMARK` context).
  - `Europe/Oslo` assumption can vary with tzdata updates, affecting comparability over time.
  - Deprecated API benchmarks may disappear post-Qt 6.9 cleanup, reducing historical continuity.
- **Study notes**:
  - The suite mixes broad API coverage with fixed-size iteration patterns (`1000` loops for “current”/parse paths).
  - Date-range benchmarks intentionally span historical/future periods to exercise calendar conversion paths beyond modern dates.
  - Presence of UTC vs local/zone variants (`equivalentUtc`, `lessThanUtc`, `fromMSecsSinceEpochUtc`) highlights conversion/comparison overhead boundaries.

