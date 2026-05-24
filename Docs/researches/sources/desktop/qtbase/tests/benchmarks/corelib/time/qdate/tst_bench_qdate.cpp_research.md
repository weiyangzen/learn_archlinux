# Research: sources/desktop/qtbase/tests/benchmarks/corelib/time/qdate/tst_bench_qdate.cpp

Source group: `group-016930-b3eab218803a`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE: `sources/desktop/qtbase/tests/benchmarks/corelib/time/qdate/CMakeLists.txt`

- **Purpose**
  - Declares a Qt benchmark target `tst_bench_qdate` for QDate performance tests.

- **Important symbols/configuration**
  - `qt_internal_add_benchmark(tst_bench_qdate ...)`: Qt-internal CMake helper for benchmark executables.
  - `SOURCES`: single source file `tst_bench_qdate.cpp`.
  - `LIBRARIES`: links against `Qt::Test` (QTest benchmark framework).

- **Dependencies**
  - Build-time: Qt’s internal CMake API, `Qt::Test`.
  - Source dependency: `tst_bench_qdate.cpp`.

- **Integration role**
  - Wires this benchmark into QtBase’s benchmark suite under corelib/time/qdate.
  - Minimal target definition; behavior is entirely in the C++ test file.

- **Risks**
  - Uses internal macro (`qt_internal_add_benchmark`), so portability outside Qt’s build system is limited.
  - No extra compile/link options here; benchmark behavior depends on higher-level test infrastructure defaults.

- **Study notes**
  - This file is intentionally thin; investigate Qt benchmark macro behavior in shared test CMake logic for runner flags/output formats.


### FILE: `sources/desktop/qtbase/tests/benchmarks/corelib/time/qdate/tst_bench_qdate.cpp`

- **Purpose**
  - Micro-benchmarks key `QDate` operations (construction, field accessors, arithmetic, parsing) using QTest’s `QBENCHMARK` harness.

- **Important symbols/configuration**
  - `class tst_QDate : public QObject` with `Q_OBJECT` and private benchmark slots.
  - Julian-day constants:
    - `JULIAN_DAY_2010 = 2455198`
    - `JULIAN_DAY_2011 = 2455563`
    - `JULIAN_DAY_2020 = 2458850`
  - Helpers:
    - `daily(start,end)`: materializes per-day `QDate` list via `QDate::fromJulianDay`.
    - `yearly(first,last)`: creates one fixed date (`Mar 21`) per year.
  - Benchmarked methods include: `year/month/day/dayOfWeek/dayOfYear`, `daysInMonth/daysInYear/isLeapYear`, `getDate/setDate`, `addDays/addMonths/addYears`, and `fromString`.
  - Data-driven parsing benchmark via `fromString_data()` with `QTest::addColumn` + `newRow`.
  - Includes known invalid format case (`"YYYYMMDD"`) marked with `QTBUG-124465`.
  - Entry point: `QTEST_MAIN(tst_QDate)`.

- **Dependencies**
  - QtCore: `QDate`, `QList`, `QString`.
  - QtTest: `QTest`, `QBENCHMARK`, data table/fetch macros.
  - `Qt::StringLiterals` for `_s` UTF-16 string literals.

- **Integration role**
  - Provides repeatable performance signals for date APIs in QtBase CI/perf runs.
  - Complements correctness tests by focusing on runtime cost across broad date ranges (e.g., years 1601–2401, Julian-day spans).

- **Risks**
  - Potential dead-code elimination risk: some accessor benchmark loops ignore return values (`year()`, etc.); framework usually mitigates, but this can still bias very small ops.
  - Input materialization (`QList<QDate>`) occurs outside `QBENCHMARK`, which is good for isolating operation cost, but cache effects may differ from real-world mixed workloads.
  - Parsing benchmark includes invalid format row; results may mix fast-fail and successful parse paths, so interpretation needs per-row granularity.
  - `monthLengths()` folds validity + month-length creation together, so it is not a pure `daysInMonth()` microbenchmark.

- **Study notes**
  - Compare relative cost classes: field accessors vs calendar arithmetic vs parsing.
  - Track whether `fromString(..., baseYear)` overload semantics changed across Qt versions when reading trends.
  - If extending benchmarks, separate success/failure parse cases and consume accessor results explicitly to reduce optimizer ambiguity.

