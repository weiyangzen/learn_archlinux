# Research: sources/desktop/qtbase/tests/benchmarks/corelib/thread/qmutex/tst_bench_qmutex.cpp

Source group: `group-016924-da37522144b8`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/desktop/qtbase/tests/benchmarks/corelib/thread/qmutex/CMakeLists.txt`
**Purpose**
- Declares the `tst_bench_qmutex` benchmark target for Qt’s benchmark suite.

**Important symbols / configuration**
- `qt_internal_add_benchmark(tst_bench_qmutex ...)`: registers a Qt-internal benchmark executable.
- `SOURCES`: `tst_bench_qmutex.cpp`.
- `LIBRARIES`: links `Qt::CorePrivate` and `Qt::Test`.

**Dependencies**
- Build-time dependency on Qt’s internal benchmark/test infrastructure.
- `Qt::CorePrivate` suggests private QtCore APIs are used by the benchmark source.

**Integration role**
- Connects this benchmark into QtBase test/benchmark build graph so it can be run with other corelib threading performance tests.

**Risks**
- Use of `Qt::CorePrivate` can make benchmark sensitive to private API/layout changes.
- As an internal helper macro, behavior may differ from public CMake APIs across Qt versions.

**Study notes**
- This file is purely wiring; all runtime behavior and measurement logic is in `tst_bench_qmutex.cpp`.

---

### `sources/desktop/qtbase/tests/benchmarks/corelib/thread/qmutex/tst_bench_qmutex.cpp`
**Purpose**
- Measures mutex-related costs across scenarios:
  - no-thread loop baseline,
  - uncontended lock/unlock,
  - construction overhead,
  - contended multi-thread workloads,
  - comparison of native mutex API vs `QMutex` vs `QMutexLocker`.

**Important symbols / configuration**
- `tst_QMutex` (`QObject` test class) with benchmark slots.
- `threadCount = qMax(2, QThread::idealThreadCount())`: ensures at least 2 worker threads.
- Static synchronization barriers: `semaphore1..4` (`QSemaphore`) coordinate phase-aligned benchmark rounds.
- Native abstraction layer:
  - Unix: `pthread_mutex_t` by default (`USE_SEM_T` opt-in for `sem_t`).
  - Windows: `CRITICAL_SECTION`.
  - Helper wrappers `NativeMutexInitialize/Destroy/Lock/Unlock`.
- Bench data tables:
  - `noThread_data()` cases: `noLock`, `QMutex`, `QMutexLocker`.
  - `contendedNative_data()` parameters: `iterations`, `msleepDuration`, `use2mutexes`.
- Worker thread classes:
  - `NativeMutexThread`, `QMutexThread`, `QMutexLockerThread`.
  - Each runs loop: barrier sync -> lock pattern -> optional sleep -> yield.
- `QBENCHMARK` wraps measured section in each test.
- `QTEST_MAIN(tst_QMutex)` provides test entry point.

**Dependencies**
- QtCore/QtTest (`QMutex`, `QMutexLocker`, `QThread`, `QSemaphore`, benchmark framework).
- `QtCore/private/qvolatile_p.h` for `QtPrivate::volatilePreIncrement` (private API).
- Platform threading primitives (`pthread`/`semaphore.h` or Win32 critical sections).

**Integration role**
- Serves as performance regression signal for Qt mutex primitives and lock wrappers.
- Gives comparative overhead data between Qt wrappers and native platform primitives under aligned workloads.

**Risks**
- Benchmark realism limits:
  - `QThread::yieldCurrentThread()` and optional sleeps can dominate/smear mutex cost.
  - Scheduler/CPU topology heavily affect contention numbers.
- Cross-platform comparability is imperfect (`pthread_mutex_t` vs `CRITICAL_SECTION` semantics differ).
- Private API usage (`qvolatile_p.h`) may break or shift behavior across Qt internals.
- Potential deadlock risk in two-mutex mode is mitigated here because all threads lock in identical order (`mutex1` then `mutex2`).
- Correct shutdown depends on barrier protocol; logic appears deliberate but is synchronization-complex.

**Study notes**
- The semaphore handshake is central: it creates repeatable synchronized benchmark phases across all worker threads.
- “baseline” contended row (`iterations=0`) isolates framework/barrier overhead from lock work.
- Useful reading axis when interpreting results:
  1. `Native` vs `QMutex` for wrapper overhead,
  2. `QMutex` vs `QMutexLocker` for RAII overhead,
  3. one mutex vs two mutexes for compounded contention/ordering cost,
  4. sleep duration variations for contention profile shifts.

