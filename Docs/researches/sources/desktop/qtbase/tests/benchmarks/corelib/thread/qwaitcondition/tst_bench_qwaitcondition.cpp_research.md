# Research: sources/desktop/qtbase/tests/benchmarks/corelib/thread/qwaitcondition/tst_bench_qwaitcondition.cpp

Source group: `group-016928-c2c82d3fc7db`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/desktop/qtbase/tests/benchmarks/corelib/thread/qwaitcondition/CMakeLists.txt`

**Purpose**
- Declares one Qt benchmark target: `tst_bench_qwaitcondition`.

**Important symbols/configuration**
- `qt_internal_add_benchmark(...)`
- Source set: `tst_bench_qwaitcondition.cpp`
- Link dependency: `Qt::Test`

**Dependencies**
- Qt internal CMake API for tests/benchmarks.
- Qt Test module for benchmark/test macros and runner integration.

**Integration role**
- Build-system entry point that wires this benchmark into QtBase benchmark suites.

**Risks**
- Minimal; main risk is build coupling to internal Qt CMake functions (`qt_internal_add_benchmark`).

**Study notes**
- This file is purely target wiring; performance logic is entirely in the `.cpp` benchmark source.

---

## FILE: `sources/desktop/qtbase/tests/benchmarks/corelib/thread/qwaitcondition/tst_bench_qwaitcondition.cpp`

**Purpose**
- Microbenchmark comparing thread handoff/wakeup behavior across:
  - `QWaitCondition` + `QMutex`
  - `QWaitCondition` + `QReadWriteLock` (write lock path)
  - `std::condition_variable` + `std::mutex`
  - `std::condition_variable_any` + `QMutex`
  - `std::condition_variable_any` + `QReadWriteLock`

**Important symbols/configuration**
- Test class: `tst_QWaitCondition` with multiple benchmark slots.
- Shared globals:
  - `int turn`
  - `const int threadCount = 10`
  - `QWaitCondition cond`
  - `std::condition_variable cv`
  - `std::condition_variable_any cva`
- Core worker template: `OscillateThread<Cond, Mutex, Locker>`.
- Specialization for `QWaitCondition` due to different wait API shape.
- Workload:
  - 10 threads, each loops 5000 times.
  - Token-passing via `turn`; active thread advances `turn` then `notify_all`/`wakeAll`.
- Benchmark matrix data (`timeout`): `0`, `1`, `1000`, `ULONG_MAX` (“forever”).
- Notable portability branch:
  - For std CV path, `timeout==0` uses `wait_for(1ns)` because of Windows zero-timeout unlock behavior note.

**Dependencies**
- Qt Core threading (`QThread`, `QMutex`, `QReadWriteLock`, lockers, `QWaitCondition`).
- Qt Test (`QBENCHMARK`, `QFETCH`, data rows, `QTEST_MAIN`).
- C++ std threading primitives (`std::mutex`, `std::condition_variable`, `std::condition_variable_any`, `std::unique_lock`).

**Integration role**
- Provides comparative performance coverage between Qt and std condition-variable primitives in a contention-heavy oscillation scenario.

**Risks / caveats**
- `notify_all`/`wakeAll` creates thundering-herd behavior; benchmark reflects that pattern, not one-to-one signal usage.
- Global condition variables and `turn` are shared state; correctness relies on lock discipline in each worker path.
- Different timeout semantics/APIs across Qt and std may affect strict comparability.
- `QReadWriteLock` path uses write lock only; does not represent reader/writer mixed workloads.

**Study notes**
- The `WriteLocker` adapter (for `condition_variable_any` + `QReadWriteLock`) is key: it provides BasicLockable-compatible `lock()` via `relock()`.
- While-loop predicate checks correctly handle spurious wakeups.
- Useful file for understanding cross-library synchronization benchmark methodology inside Qt’s test harness.

