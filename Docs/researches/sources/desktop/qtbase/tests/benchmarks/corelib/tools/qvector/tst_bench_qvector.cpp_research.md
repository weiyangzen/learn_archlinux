# Research: sources/desktop/qtbase/tests/benchmarks/corelib/tools/qvector/tst_bench_qvector.cpp

Source group: `group-016946-664549e3f59f`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE: `sources/desktop/qtbase/tests/benchmarks/corelib/tools/qvector/CMakeLists.txt`

**Purpose**
- Declares benchmark target `tst_bench_qvector` for Qt Core container performance tests.

**Important symbols/configuration**
- `qt_internal_add_benchmark(tst_bench_qvector ...)` sets up a Qt Test benchmark executable.
- Sources: `tst_bench_qvector.cpp`, `outofline.cpp`.
- Include dir: local `.` so `qrawvector.h` is directly included.
- Linked libs: `Qt::CorePrivate` and `Qt::Test`.

**Dependencies**
- Internal Qt build macros and private Core internals (`Qt::CorePrivate`), not just public APIs.

**Integration role**
- Build glue for the benchmark suite under `qtbase/tests/benchmarks/corelib/tools/qvector`.

**Risks**
- Dependency on `Qt::CorePrivate` makes this benchmark sensitive to internal Qt layout/API changes.

**Study notes**
- This file is minimal; behavior is driven almost entirely by the two source files it compiles.

---

### FILE: `sources/desktop/qtbase/tests/benchmarks/corelib/tools/qvector/outofline.cpp`

**Purpose**
- Provides out-of-line helpers used by benchmarks plus low-level `QVectorData` allocation/reallocation/free/growth functions needed by local `QRawVector` implementation.

**Important symbols/configuration**
- Global `double accumulate` used to prevent benchmark loops from being optimized away.
- Helper functions:
  - `qvector_fill_and_return_helper()`
  - `qrawvector_fill_and_return_helper()`
  - `mixedvector_fill_and_return_helper()`
  - `stdvector_fill_and_return_helper()`
- Defines `QVectorData::shared_null`.
- Memory path split by `alignmentThreshold()`:
  - aligned path: `qMallocAligned` / `qReallocAligned` / `qFreeAligned`
  - fallback: `malloc` / `realloc` / `free`
- Growth uses `qCalculateGrowingBlockSize(...).elementCount`.

**Dependencies**
- Qt container internals and allocation helpers; C stdlib allocators; STL vector.

**Integration role**
- Supports benchmarked conversion/fill scenarios and supplies backing allocation behavior for `QRawVector` declared in `qrawvector.h`.

**Risks**
- Reimplements private container internals locally; any upstream ABI/layout shift can break assumptions.
- `QRawVector` helper path can be invalid in Qt 6 context (also noted in test file comments).

**Study notes**
- This file is the bridge between benchmark logic and container-memory mechanics.

---

### FILE: `sources/desktop/qtbase/tests/benchmarks/corelib/tools/qvector/qrawvector.h`

**Purpose**
- Defines an experimental/custom `QRawVector<T>` container emulating Qt 5-style vector internals for benchmark comparison.

**Important symbols/configuration**
- Constants/globals:
  - `const int million = 1000000`
  - `extern double accumulate`
- Core internal structs:
  - `QVectorData` (refcount/size/alloc/capacityReserved/offset + static alloc APIs)
  - `QVectorTypedData<T>`
- `QRawVector<T>` key behaviors:
  - Manual allocation/reallocation/free with type-trait branches (`QTypeInfo<T>::isComplex`, `isRelocatable`)
  - Qt-like API (`append`, `insert`, `erase`, `fill`, `mid`, `toList`, iterators, STL compat adapters)
  - `mutateToVector()` performs pointer-level reinterpretation into `QVector<T>`
- `mutateToVector()` contains hard assertion:
  - `Q_ASSERT(!"Fix QTBUG-95061 before calling this; it is broken beyond repair");`

**Dependencies**
- Qt Core internals/private headers (`qtools_p.h`, refcount/type traits/assert/macros) and STL algorithms/containers.
- Requires out-of-line `QVectorData` methods from `outofline.cpp`.

**Integration role**
- Serves as alternative container under test against `QVector` and `std::vector` in benchmarks.

**Risks**
- High: deep reliance on internal memory layout and reinterpret-cast hacks.
- Explicitly known broken conversion path in Qt 6 (`QTBUG-95061`).
- Manual memory/object-lifetime management raises correctness risk (exception-safety, relocation semantics).

**Study notes**
- Treat as benchmark scaffolding, not production-safe container code.
- Most interesting area for analysis: trait-dependent `realloc` path and ownership transitions.

---

### FILE: `sources/desktop/qtbase/tests/benchmarks/corelib/tools/qvector/tst_bench_qvector.cpp`

**Purpose**
- Implements Qt Test benchmarks comparing read/pop/fill-return performance across `QVector`, `std::vector`, and custom `QRawVector`.

**Important symbols/configuration**
- `TEST_RAW 0` disables `QRawVector` -> `QVector` mutation benchmark due to Qt 6 incompatibility (`QTBUG-95061`).
- Benchmark methods grouped by container family:
  - `qvector_*`
  - `stdvector_*`
  - `qrawvector_*`
  - `mixedvector_fill_and_return`
- `calibration()` baseline loop.
- `QBENCHMARK` wraps measured blocks.
- Uses global `accumulate` side effects to resist loop elimination.

**Dependencies**
- Qt Test framework (`QTEST_MAIN`, `QBENCHMARK`, `QVERIFY`)
- `qrawvector.h` and helper functions in `outofline.cpp`
- STL vector

**Integration role**
- Main executable test logic compiled by CMake target `tst_bench_qvector`.

**Risks**
- `mixedvector_fill_and_return()` currently calls `stdvector_fill_and_return_helper()` (not `mixedvector_fill_and_return_helper()`), so “mixed” case may not measure intended conversion path.
- Results may be noisy/non-portable due to allocator/runtime/compiler differences.
- Disabled raw conversion benchmark indicates incomplete Qt 6 adaptation.

**Study notes**
- Key comparison axes are access pattern, mutation pattern (`pop_back`), and return-by-value construction cost.
- If validating intent, first check whether the mixed benchmark function call mismatch is deliberate or a test bug.

