# Research: sources/desktop/qtbase/tests/benchmarks/gui/kernel/qguimetatype/tst_qguimetatype.cpp

Source group: `group-016968-7afc4029c1d4`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/desktop/qtbase/tests/benchmarks/gui/kernel/qguimetatype/CMakeLists.txt`

**Purpose**
- Declares a Qt benchmark target `tst_bench_qguimetatype` for GUI metatype performance testing.

**Important symbols/configuration**
- `qt_internal_add_benchmark(...)`: Qt internal CMake helper to register a benchmark executable.
- `SOURCES`: includes `tst_qguimetatype.cpp`.
- `LIBRARIES`: links `Qt::Gui` and `Qt::Test`.

**Dependencies**
- Build-time: Qt internal CMake API.
- Link-time: GUI metatype definitions from `Qt::Gui`, benchmark/test framework from `Qt::Test`.

**Integration role**
- Wires this benchmark into the broader `qtbase` benchmark suite under `tests/benchmarks/gui/kernel`.
- Ensures the source file is built with the correct Qt modules for metatype coverage.

**Risks**
- Uses `qt_internal_add_benchmark` (internal API), so external consumers cannot treat this as a stable public build pattern.
- Any missing GUI/Test linkage would break runtime type iteration or benchmark harness behavior.

**Study notes**
- Minimal target config; behavior is almost entirely in `tst_qguimetatype.cpp`.
- Good entry point for understanding Qt benchmark registration conventions.

---

## FILE: `sources/desktop/qtbase/tests/benchmarks/gui/kernel/qguimetatype/tst_qguimetatype.cpp`

**Purpose**
- Benchmarks `QMetaType` construction/destruction costs for all valid GUI metatypes, both default construction and copy construction.

**Important symbols/configuration**
- Test class: `tst_QGuiMetaType : QObject` with private slots:
  - `constructInPlace_data()`, `constructInPlace()`
  - `constructInPlaceCopy_data()`, `constructInPlaceCopy()`
- Data setup helper: `constructableGuiTypes()`
  - Iterates `[QMetaType::FirstGuiType, QMetaType::LastGuiType]`.
  - Adds rows only for valid metatypes (`metaType.isValid()`), keyed by `metaType.name()`.
- Benchmark loops:
  - `QBENCHMARK { for (int i = 0; i < 100000; ++i) ... }`
  - Measures repeated `type.construct(...)` + `type.destruct(...)`.
- Memory handling:
  - Aligned in-place storage via `qMallocAligned(size, 2 * sizeof(qlonglong))`.
  - RAII cleanup via `qScopeGuard`.
  - Copy-source object via `type.create()` / `type.destroy(other)`.
- Test harness entry: `QTEST_MAIN(tst_QGuiMetaType)`.

**Dependencies**
- Qt Test framework: `qtest.h`, `QBENCHMARK`, `QFETCH`, data-driven test APIs.
- Qt Core metatype system: `QtCore/qmetatype.h` (`QMetaType` operations).
- Qt Core utility: `QScopeGuard`.
- Implicit GUI type registration provided by linked `Qt::Gui`.

**Integration role**
- Validates and profiles generic metatype lifecycle behavior across GUI types.
- Serves as regression/perf signal for metatype internals in Qt GUI-related code paths.

**Risks**
- Benchmarks include both construct and destruct in one loop; cannot isolate each cost independently.
- `100000` fixed iterations may behave differently across platforms/optimizers; comparisons should control environment.
- Alignment assumption (`2 * sizeof(qlonglong)`) is explicit; if a type required stricter alignment, this could become fragile.
- Uses runtime-created copy object (`type.create()`); if a metatype has unusual construction semantics, results may reflect that overhead.

**Study notes**
- Good example of Qt data-driven benchmarking across type-id ranges.
- `construct(storage, /*copy=*/0)` vs `construct(storage, other)` clearly separates default vs copy construction paths.
- Pre-benchmark `QCOMPARE(...)` sanity checks ensure construction succeeds before timing.

