# Research: sources/desktop/qtbase/tests/benchmarks/corelib/io/qfileinfo/tst_bench_qfileinfo.cpp

Source group: `group-016878-331a16a54ec1`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE: `sources/desktop/qtbase/tests/benchmarks/corelib/io/qfileinfo/CMakeLists.txt`

**Purpose**
- Declares a Qt benchmark target `tst_bench_qfileinfo` for `QFileInfo` performance tests.

**Important symbols/configuration**
- `qt_internal_add_benchmark(...)`: Qt-internal CMake helper for benchmark executables.
- `SOURCES`: `tst_bench_qfileinfo.cpp`.
- `LIBRARIES`: links `Qt::CorePrivate` and `Qt::Test`.

**Dependencies**
- Build-time dependence on Qt’s internal CMake API and benchmark/test infrastructure.
- Runtime/test behavior depends on Qt Core + Qt Test modules.

**Integration role**
- Connects the benchmark source into QtBase’s benchmark suite so it is discovered/built with other corelib/io benchmarks.

**Risks**
- `Qt::CorePrivate` usage ties test to private API internals, which can change more frequently than public API.
- If internal benchmark macros change, this target may break at configure/build time.

**Study notes**
- This file is thin glue; most behavior is in the C++ benchmark implementation.

---

### FILE: `sources/desktop/qtbase/tests/benchmarks/corelib/io/qfileinfo/tst_bench_qfileinfo.cpp`

**Purpose**
- Benchmarks `QFileInfo` operations:
  - `exists()` via temporary object vs static call.
  - `QFileInfo` equality comparison with cached metadata.
  - Windows-only symlink/junction target lookup performance.

**Important symbols/configuration**
- Test class: `tst_QFileInfo : QObject` with `private slots`.
- Benchmark macro: `QBENCHMARK { ... }`.
- Data-driven test:
  - `comparison_data()` defines `shouldExist` column/rows.
  - `comparison()` uses `QFETCH(bool, shouldExist)`.
- Entry point: `QTEST_MAIN(tst_QFileInfo)`.
- Windows-guarded slots under `#if defined(Q_OS_WIN)`:
  - `symLinkTargetPerformanceLNK()`
  - `junctionTargetPerformanceMountpoint()`

**Dependencies**
- Qt modules/types: `QCoreApplication`, `QFileInfo`, `QFile`, `QTemporaryDir`, `QDir`, `QTest`.
- Private header: `private/qfsfileengine_p.h` (internal FS engine details).
- Shared test helper: `../../../../shared/filesystem.h` (`FileSystem::createNtfsJunction`).
- Windows APIs/macros in guarded code: mount-point volume query and Win32 error codes.

**Integration role**
- Provides performance regression coverage for core file-info paths in QtBase benchmarks, including platform-specific path resolution costs on Windows.

**Risks**
- Filesystem benchmarks are environment-sensitive (disk type, antivirus, caching, permissions), so timings may be noisy across machines.
- Windows tests create/remove links and directories in working dir (`link.lnk`, `mountpoint`); failures can leave artifacts.
- Private API/header coupling increases maintenance churn.
- `existsTemporary` repeatedly constructs `QFileInfo`; behavior can blur object-construction cost vs pure existence-check cost.

**Study notes**
- `comparison()` comment indicates expected fast path from cached file info; useful for understanding intended optimization behavior of `QFileInfo::operator==`.
- `setCaching(false)` in Windows-specific tests intentionally stresses target-resolution calls rather than cache hits.
- Looping 100 times inside `QBENCHMARK` in Windows tests amplifies small per-call costs for clearer signal.

