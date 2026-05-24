# Research: sources/desktop/qtbase/tests/benchmarks/corelib/itemmodels/qsortfilterproxymodel/tst_bench_qsortfilterproxymodel.cpp

Source group: `group-016888-99f566f5d1d7`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE: `sources/desktop/qtbase/tests/benchmarks/corelib/itemmodels/qsortfilterproxymodel/CMakeLists.txt`

**Purpose**
- Registers a Qt benchmark target for `QSortFilterProxyModel` performance tests.

**Important symbols/config**
- `qt_internal_add_benchmark(tst_bench_qsortfilterproxymodel ...)`: internal Qt build macro for benchmark executables.
- `SOURCES`: `tst_bench_qsortfilterproxymodel.cpp`.
- `LIBRARIES`: links `Qt::Test` (QTest benchmark framework).

**Dependencies**
- Qt’s internal CMake API (`qt_internal_add_benchmark`).
- `Qt::Test` module.

**Integration role**
- Hooks this benchmark into QtBase’s benchmark suite so it can run with other corelib/itemmodels perf tests.

**Risks**
- Uses internal Qt CMake macro; portability outside Qt’s build system is low.

**Study notes**
- Minimal build glue; all benchmark logic is in the `.cpp` file.

---

### FILE: `sources/desktop/qtbase/tests/benchmarks/corelib/itemmodels/qsortfilterproxymodel/tst_bench_qsortfilterproxymodel.cpp`

**Purpose**
- Benchmarks key `QSortFilterProxyModel` operations:
  - clearing an active filter,
  - switching source models,
  - sorting under different sensitivity/locale settings.

**Important symbols/config**
- `resizeNumberList(QStringList&, int)`: reusable numeric-string cache management; validates invariants with `QCOMPARE`.
- Test class `tst_QSortFilterProxyModel` with benchmark slots:
  - `clearFilter_data()` / `clearFilter()`
  - `setSourceModel()`
  - `sort_data()` / `sort()`
- Bench macros:
  - `QBENCHMARK_ONCE` for one-shot filter-clear timing.
  - `QBENCHMARK` for repeated timing loops.
- Data-driven setup via `QTest::addColumn`, `QTest::addRow`, `QFETCH`.

**Dependencies**
- Qt model/view + test stack:
  - `QSortFilterProxyModel`, `QStringListModel`, `QLocale`, `QStringList`
  - `QTest` benchmarking/data APIs.
- Generated MOC include: `"tst_bench_qsortfilterproxymodel.moc"`.

**Integration role**
- Provides performance regression signal for proxy-model behavior in large datasets (10K–2000K rows) and sorting across language-name strings.

**Risks**
- `clearFilter_data()` creates very large row counts (up to 2,000,000), so runtime/memory pressure can be significant in CI or constrained environments.
- In `sort_data()`, row labels/config appear inconsistent:
  - `"case sensitive, locale-aware"` passes `Qt::CaseInsensitive`.
  - Both locale-aware rows currently use `Qt::CaseInsensitive`.
  - This likely reduces intended coverage of true case-sensitive + locale-aware sorting.
- Regex-based filtering cost depends on pattern complexity and engine behavior; benchmark comparisons should keep patterns stable (which this test mostly does).

**Study notes**
- `m_numberList` is intentionally cached to avoid repeated string construction noise in benchmarks.
- `clearFilter()` verifies model/proxy row counts before and after filter operations to ensure measured work is meaningful and correctness-checked.
- `sort()` uses `QLocale::nativeLanguageName()` across language enum values to build a realistic multilingual sort corpus.

