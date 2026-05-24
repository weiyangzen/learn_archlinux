# Research: sources/desktop/qtbase/tests/benchmarks/corelib/io/qdir/10000/tst_bench_qdir_10000.cpp

Source group: `group-016874-71da7576a8ca`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/desktop/qtbase/tests/benchmarks/corelib/io/qdir/10000/CMakeLists.txt`

- **Purpose**: Defines a Qt benchmark test binary `tst_bench_qdir_10000`.
- **Important symbols/configuration**:
  - `qt_internal_add_benchmark(...)` registers this as a benchmark target (not a normal unit test target).
  - Source: `tst_bench_qdir_10000.cpp`.
  - Link dependency: `Qt::Test`.
- **Dependencies**: Qt internal CMake API + Qt Test framework.
- **Integration role**: Build-system entry point that plugs this benchmark into QtBase’s benchmark suite under `corelib/io/qdir`.
- **Risks / notes**:
  - Minimal file; main risk is coupling to Qt internal CMake macros (`qt_internal_add_benchmark`) which are not general external API.
- **Study notes**:
  - Any runtime behavior/perf interpretation is entirely in the `.cpp`; this file only wires build + linkage.

## `sources/desktop/qtbase/tests/benchmarks/corelib/io/qdir/10000/tst_bench_qdir_10000.cpp`

- **Purpose**: Micro-benchmark suite for directory traversal/stat/sorting behavior on a directory containing 10,000 files.
- **Important symbols/configuration**:
  - Test class: `tst_QDir_10000 : QObject`.
  - Lifecycle:
    - `initTestCase()`: creates `${tempPath}/test_speed`, then 10,000 files `testfile_0..9999`.
    - `cleanupTestCase()`: removes the directory recursively.
  - Benchmarked variants:
    - `sizeSpeed`, `sizeSpeedIterator`: compare `QDir::entryInfoList` vs `QDirIterator` with `QDir::Files`.
    - `sizeSpeedWithoutFilter`, `sizeSpeedWithoutFilterIterator`: traversal without file filter.
    - `sizeSpeedWithoutFileInfoList`: `entryList` + per-item `QFileInfo`.
    - `iDontWantAnyStat`, `iDontWantAnyStatIterator`: listing-only traversal (attempting minimal metadata work).
    - `sorted_byTime`, `sorted_byName`: sorting cost comparisons.
    - `sizeSpeedWithoutFilterLowLevel`: OS-native baseline (`FindFirstFileW/FindNextFile` on Windows, `opendir/readdir/stat` on POSIX).
  - Macro/runner:
    - `QBENCHMARK` for timed regions.
    - `QTEST_MAIN(tst_QDir_10000)` for test entrypoint.
- **Dependencies**:
  - Qt: `QTest`, `QDir`, `QDirIterator`, `QFile`, `QFileInfo`, `QStringList`.
  - Platform APIs:
    - Windows: `qt_windows.h`, Win32 file enumeration.
    - POSIX: `dirent.h`, `sys/stat.h`, `unistd.h`.
- **Integration role**:
  - Acts as a performance regression probe for `QDir` and `QDirIterator` behavior in Qt Core I/O layer.
  - Includes a low-level OS path to contextualize Qt abstraction overhead.
- **Risks / caveats**:
  - Uses fixed temp subdir name `test_speed`; concurrent runs can collide (`mkdir` failure).
  - `sizeSpeedWithoutFileInfoList` builds `QFileInfo(filename)` from bare names, not joined with `testdir` path; resolution depends on process CWD and may not stat intended files.
  - POSIX low-level test does `chdir(testdir)` and does not restore original CWD.
  - Benchmark data setup is heavyweight (10k file create/delete), so environment/filesystem state can strongly affect numbers.
- **Study notes**:
  - Good file for understanding Qt directory APIs vs iterator tradeoffs and sorting/filter impact.
  - For trustworthy comparisons, isolate filesystem/cache effects and verify CWD-sensitive code paths.

