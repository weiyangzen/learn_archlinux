# Research: sources/desktop/qtbase/tests/benchmarks/corelib/tools/qlist/tst_bench_qlist.cpp

Source group: `group-016939-47a189b849c5`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/desktop/qtbase/tests/benchmarks/corelib/tools/qlist/CMakeLists.txt`
- **Purpose:** Declares a Qt benchmark target `tst_bench_qlist`.
- **Important configuration/symbols:**  
  - `qt_internal_add_benchmark(tst_bench_qlist ...)`  
  - `SOURCES tst_bench_qlist.cpp`  
  - `LIBRARIES Qt::Test`
- **Dependencies:** Build-time dependency on Qt Test module (`Qt::Test`), which provides QTest/QBENCHMARK harness support.
- **Integration role:** Wires this benchmark into QtBase’s benchmark suite under `corelib/tools/qlist`, so it is discoverable/executable by Qt’s test/benchmark infrastructure.
- **Risks:** Minimal file-level risk; if `Qt::Test` linkage or internal benchmark macro behavior changes, this target may fail to build/run.
- **Study notes:** This file is purely target registration; all behavior and measurement logic is in `tst_bench_qlist.cpp`.

### `sources/desktop/qtbase/tests/benchmarks/corelib/tools/qlist/tst_bench_qlist.cpp`
- **Purpose:** Microbenchmark suite for `QList` operations across value categories (`primitive`, `relocatable/movable`, `complex`, `QString`, and `int`) to compare operation costs and code paths.
- **Important symbols/configuration:**  
  - Type models: `MyPrimitive`, `MyMovable`, `MyComplex` (all based on `MyBase`).  
  - Type traits:  
    - `Q_DECLARE_TYPEINFO(MyPrimitive, Q_PRIMITIVE_TYPE)`  
    - `Q_DECLARE_TYPEINFO(MyMovable, Q_RELOCATABLE_TYPE)`  
    - `Q_DECLARE_TYPEINFO(MyComplex, Q_COMPLEX_TYPE)`  
  - Constants: `N = 1000`, `million = 1000000`.  
  - Benchmark class: `tst_QList` with many `private Q_SLOTS` for data+test pairs.
  - Data-driven setup: `QTest::addColumn`, `QTest::newRow`, `QFETCH`.
  - Measurement blocks: `QBENCHMARK`.
  - Entry point: `QTEST_APPLESS_MAIN(tst_QList)`.
- **Dependencies:** `QList`, `QTest`, Qt meta-object system (`Q_OBJECT`, generated MOC include), and standard `<utility>`.
- **Integration role:** Acts as a regression/perf characterization test for QList behavior in QtBase. It covers append/prepend/mid insert/emplace/remove variants and `removeAll`, including a specific note for `appendOne_int` (`QTBUG-87330`).
- **Risks / caveats:**  
  - Some scenarios are intentionally extreme (`midInsertOne*`, `midEmplaceOne*` are quadratic), so runtime can be very high.  
  - Dataset sizes go up to 20M in common cases; memory/time pressure is significant.  
  - Benchmark semantics depend on type traits; incorrect `Q_DECLARE_TYPEINFO` classifications would skew conclusions.  
  - `removeFirstGeneral_impl` runs `elemCount - 1` removals while `removeFirstSpecial_impl` runs `elemCount`; direct numeric comparisons need care.
- **Study notes:**  
  - `commonBenchmark_data()` caps at 20M explicitly for cross-version comparability (comment mentions 5.15/6.0 coverage parity).  
  - `removeAll_*` uses fixed distributions (0%, 10%, 90%, 100% matches of value `5`) and verifies correctness post-benchmark (`QCOMPARE`, `QVERIFY`).  
  - `midInsertOne_impl` deliberately uses `insert(pos, 1, value)` to avoid `insert(pos, value)` calling `emplace` (explicitly documented in comment).

