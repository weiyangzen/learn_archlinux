# Research: sources/desktop/qtbase/tests/benchmarks/corelib/text/qlocale/tst_bench_qlocale.cpp

Source group: `group-016914-ae5920528b22`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/desktop/qtbase/tests/benchmarks/corelib/text/qlocale/CMakeLists.txt`
- **Purpose**: Declares a Qt benchmark executable `tst_bench_qlocale` for QLocale performance tests.
- **Important configuration**: Uses `qt_internal_add_benchmark(...)` with one source file (`tst_bench_qlocale.cpp`) and links `Qt::Test`.
- **Dependencies**: Build-time dependency on Qt’s internal CMake benchmark macro and `Qt::Test`.
- **Integration role**: Registers this benchmark in QtBase’s benchmark test tree under `corelib/text/qlocale`.
- **Risks**: Minimal file-level risk; behavior depends on internal Qt build macros (`qt_internal_add_benchmark`) remaining stable.
- **Study notes**: This file is purely wiring; all benchmark logic and test-data complexity lives in the `.cpp`.

## FILE: `sources/desktop/qtbase/tests/benchmarks/corelib/text/qlocale/tst_bench_qlocale.cpp`
- **Purpose**: Microbenchmark suite for `QLocale` construction, case conversion, and numeric parsing (`toLongLong`, `toULongLong`, `toDouble`) across many locale/script/territory combinations.
- **Important symbols/configuration**:
  - `class tst_QLocale : public QObject` with many `private Q_SLOTS` benchmark cases.
  - `QBENCHMARK` wrappers plus `LOOP(s)` macro (`5000` iterations) to increase per-cycle timing signal.
  - Data-driven setup via `QTest::addColumn`, `QTest::newRow`, `QFETCH`.
  - Coverage of constructor overloads:
    - from locale string
    - from `Language/Script/Territory` triples and subsets
  - Numeric parsing test generators:
    - `toWholeCommon_data<Integer>()` shared for signed/unsigned integer parsing scenarios.
  - Known expected gaps:
    - `QEXPECT_FAIL` for localized infinity/NaN (`QTBUG-95460`) in `toDouble()`.
  - Entrypoint: `QTEST_MAIN(tst_QLocale)` + generated MOC include.
- **Dependencies**:
  - Qt Core/locale APIs: `QLocale`, `QString`, Unicode/locale tokens.
  - Qt Test framework: benchmark harness and data-driven test macros.
  - Standard library limits: `std::numeric_limits`.
- **Integration role**:
  - Acts as regression/perf guardrail for locale-sensitive parsing and transformation paths in Qt Core.
  - Exercises tricky i18n cases (Arabic/Farsi signs, multi-character exponents, grouping separators, Han script variants).
- **Risks**:
  - Benchmark stability may vary by host locale data/ICU backend/platform behavior.
  - Tight coupling to locale semantics means changes in locale tables can shift pass/fail/perf baselines.
  - `LOOP(5000)` can mask micro-level differences if compiler/runtime optimizations change.
  - Known failing localized NaN/Inf cases are documented but still intentional failures.
- **Study notes**:
  - Good reference for expected parsing behavior across whitespace, grouping, sign handling, scientific notation, and special floats.
  - Constructor benchmarks are systematically partitioned by input specificity (full tag vs partial tags), useful for profiling lookup-path cost.

