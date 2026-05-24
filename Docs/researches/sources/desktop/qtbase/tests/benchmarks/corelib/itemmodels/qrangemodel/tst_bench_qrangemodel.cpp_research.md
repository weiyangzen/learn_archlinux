# Research: sources/desktop/qtbase/tests/benchmarks/corelib/itemmodels/qrangemodel/tst_bench_qrangemodel.cpp

Source group: `group-016887-bd26e381da29`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE: `sources/desktop/qtbase/tests/benchmarks/corelib/itemmodels/qrangemodel/CMakeLists.txt`

- **Purpose**: Registers a Qt benchmark target `tst_bench_qrangemodel` for QRangeModel performance tests.
- **Important configuration**:
  - Uses `qt_internal_add_benchmark(...)`.
  - Single source: `tst_bench_qrangemodel.cpp`.
  - Links against `Qt::Test` only.
- **Dependencies**:
  - Qt internal CMake API for benchmark targets.
  - Qt Test framework runtime/macros.
- **Integration role**:
  - Hooks this benchmark into QtBase’s benchmark suite under `corelib/itemmodels/qrangemodel`.
- **Risks / caveats**:
  - `qt_internal_add_benchmark` is internal API; behavior/availability can change with Qt internals.
  - Minimal linkage means benchmark must rely on transitive QtCore linkage from source includes/build setup.
- **Study notes**:
  - Build metadata is intentionally minimal; most semantics are in test source.
  - Good entry point for understanding how Qt organizes internal benchmarks vs regular tests.

---

### FILE: `sources/desktop/qtbase/tests/benchmarks/corelib/itemmodels/qrangemodel/tst_bench_qrangemodel.cpp`

- **Purpose**: Microbenchmarks `QRangeModel` behavior versus baseline model paths (`QStringListModel`, `QAbstractItemModel::match`) for:
  - read access on large string collections,
  - role access for `Q_GADGET`/`QObject` items,
  - write access via `setData`,
  - `match()` performance across int/string/QObject-backed data.

- **Important symbols and configuration**:
  - `Gadget` (`Q_GADGET`) with properties `display`, `toolTip`, `user`.
  - `QRangeModel::RowOptions<Gadget>` sets `RowCategory::MultiRoleItem`.
  - `FastGadget` + specialized `QRangeModel::ItemAccess<FastGadget>` provides manual role read/write dispatch (bypassing generic meta-object path).
  - `Person` (`QObject`) with `name`/`age` properties and `RowOptions<Person>` as `MultiRoleItem`.
  - Benchmark test class `tst_bench_QRangeModel` with data-driven cases:
    - `stringList` compares `QStringListModel`, `QRangeModel(std::vector<QString>)`, `QRangeModel(std::array<QString,100000>)`.
    - `gadgetReadAccess` / `gadgetWriteAccess` compare gadget/table/fast-gadget models.
    - `matchIntRange`, `matchStringRange`, `matchQObjectRange` compare `QRangeModel::match` vs base `QAbstractItemModel::match`.
  - Uses `QBENCHMARK` blocks and `QTEST_MAIN`.

- **Dependencies**:
  - Qt Test (`QTest`, `QBENCHMARK`, data-table macros, `QVERIFY`).
  - Qt Core model APIs: `QRangeModel`, `QAbstractItemModel`, `QStringListModel`, roles/match flags.
  - C++ STL: `std::array`, `std::vector`, `std::unique_ptr`, `std::shared_ptr`.

- **Integration role**:
  - Serves as performance regression coverage for `QRangeModel` item/role adaptation and matching logic in Qt corelib itemmodels.
  - Exercises multiple container and item-representation paths likely used by production models.

- **Risks / caveats**:
  - Multiple `QBENCHMARK` blocks in single test function can complicate result interpretation across runs.
  - Data sizes differ by scenario (100000 ints vs 10000 strings/QObjects), so cross-case comparisons are not apples-to-apples.
  - `gadgetReadAccess_data` uses very small datasets (single item), emphasizing access overhead, not scaling behavior.
  - Role lookup in `matchQObjectRange` uses `roleNames().key("name")`; if role mapping changes, benchmark intent could drift.
  - `setData` benchmarks include `QVERIFY`; assertion overhead is small but present.

- **Study notes**:
  - File demonstrates Qt’s extensibility points for `QRangeModel`: `RowOptions<T>` and `ItemAccess<T>`.
  - `FastGadget` is a focused pattern to measure/customize role access performance separate from generic gadget reflection.
  - `match()` sections are useful for understanding optimized-path claims: direct typed values vs `QVariant`, and overridden vs base implementation behavior.

