# Research: sources/desktop/qtbase/tests/benchmarks/network/access/qfile_vs_qnetworkaccessmanager/CMakeLists.txt

Source group: `group-016991-067f2d9b4aff`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/desktop/qtbase/tests/benchmarks/network/access/qfile_vs_qnetworkaccessmanager/CMakeLists.txt`

**Purpose**
- Declares a Qt benchmark target `tst_bench_qfile_vs_qnetworkaccessmanager` for comparing local-file read paths.

**Important symbols/configuration**
- `qt_internal_add_benchmark(...)` registers this as an internal Qt benchmark executable.
- `SOURCES`: `main.cpp`.
- `LIBRARIES`: `Qt::Network`, `Qt::Test`.

**Dependencies**
- Build-time dependency on Qt test framework and Qt networking module.

**Integration role**
- Hooks this benchmark into QtBase’s benchmark test tree so it can run with Qt’s test/benchmark infrastructure.

**Risks / caveats**
- No extra compile definitions or platform guards here; behavior differences are handled (or not) in code.

**Study notes**
- Minimal build file; all benchmark logic and assumptions are in `main.cpp`.

---

## FILE: `sources/desktop/qtbase/tests/benchmarks/network/access/qfile_vs_qnetworkaccessmanager/main.cpp`

**Purpose**
- Benchmarks three local-file read strategies:
- `QNetworkAccessManager` async-style (`qnamFileRead`).
- `QNetworkAccessManager` immediate-finished path (`qnamImmediateFileRead`).
- Direct `QFile` read (`qfileFileRead`).

**Important symbols/configuration**
- Test class: `qfile_vs_qnetworkaccessmanager : QObject`.
- Test lifecycle slots: `initTestCase()`, `cleanupTestCase()`.
- Bench slots: `qnamFileRead()`, `qnamImmediateFileRead()`, `qfileFileRead()`.
- Iteration helpers:
- `qnamFileRead_iteration(...)` uses `QTestEventLoop` + `finished()` signal wait.
- `qnamImmediateFileRead_iteration(...)` asserts `reply->isFinished()`.
- `qfileFileRead_iteration()` resets `QTemporaryFile` and `readAll()`.
- `static const int iterations = 10`.
- Test data size in `initTestCase()`:
- Writes 100 chunks of 1 MiB (`QByteArray(1*1024*1024, 'x')`) into `QTemporaryFile` (~100 MiB total).
- Tracks byte count in `size`.

**Dependencies**
- Qt Test/benchmark macros (`QTEST_MAIN`, `QBENCHMARK_ONCE`, `QVERIFY`).
- Qt Network (`QNetworkAccessManager`, `QNetworkRequest`, `QNetworkReply`).
- Qt Core (`QTemporaryFile`, `QElapsedTimer`, `QFile`, `QUrl`).

**Integration role**
- Runs as a Qt benchmark binary and prints throughput (`KB/sec`) after benchmark loops.
- Uses warmup (3 dry runs) before timed benchmark loops.

**Risks / caveats**
- Uses `readAll()` on ~100 MiB each iteration, causing large transient allocations and potential allocator/cache effects.
- No explicit validation that bytes read match `size`; benchmark measures speed, not correctness robustness.
- `QBENCHMARK_ONCE` plus manual `QElapsedTimer` can make interpretation tricky (two timing mechanisms in same scope, though only one is used for printed speed).
- `qnamFileRead_iteration` waits up to 10s via `QTestEventLoop`; failure is timeout-asserted.
- `qnamImmediateFileRead_iteration` assumes local-file GET replies are immediately finished; backend/platform changes could break this assumption.

**Study notes**
- Good microbenchmark for local-file path overhead comparison (`QFile` vs `QNAM file://`).
- Comment `// 100 MB or 10 MB` is inconsistent with current math (~100 MiB), worth treating as stale comment.

