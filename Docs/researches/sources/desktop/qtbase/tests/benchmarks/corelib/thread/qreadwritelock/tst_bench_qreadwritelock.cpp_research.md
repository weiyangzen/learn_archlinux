# Research: sources/desktop/qtbase/tests/benchmarks/corelib/thread/qreadwritelock/tst_bench_qreadwritelock.cpp

Source group: `group-016925-023405a51d54`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE: `sources/desktop/qtbase/tests/benchmarks/corelib/thread/qreadwritelock/CMakeLists.txt`
- **Purpose**: Declares a Qt benchmark target `tst_bench_qreadwritelock` for measuring lock behavior in Qt Core thread primitives.
- **Important configuration**:
  - Uses `qt_internal_add_benchmark(...)` (Qt internal test/benchmark build macro).
  - Compiles single source: `tst_bench_qreadwritelock.cpp`.
  - Links `Qt::CorePrivate` and `Qt::Test`.
- **Dependencies**:
  - Build-system-level dependency on Qt’s internal CMake API (`qt_internal_add_benchmark`).
  - Runtime/test framework dependency on Qt Test module.
- **Integration role**:
  - Wires this benchmark into QtBase benchmark suite; likely picked up by Qt’s CI/perf test infrastructure.
- **Risks / caveats**:
  - `Qt::CorePrivate` couples benchmark to internal Qt APIs/ABI expectations.
  - Internal CMake macro may not be stable outside Qt’s own superbuild context.
- **Study notes**:
  - This file is purely target wiring; all performance methodology and lock comparisons are in the `.cpp`.

### FILE: `sources/desktop/qtbase/tests/benchmarks/corelib/thread/qreadwritelock/tst_bench_qreadwritelock.cpp`
- **Purpose**: Microbenchmark suite comparing uncontended and multi-threaded read/write performance across Qt locks and std locks.
- **Important symbols / structure**:
  - `tst_QReadWriteLock` test class with benchmark slots:
    - `uncontended[_data]`, `readOnly[_data]`, `writeOnly[_data]`.
  - `Iterations = 1000000` controls per-thread loop size.
  - `threadCount` initialized from `qMax(2, QThread::idealThreadCount())`.
  - `FunctionPtrHolder` + `Q_DECLARE_METATYPE` enables data-driven dispatch via stored function pointers.
  - Template drivers:
    - `testUncontended<Mutex, Locker>()`
    - `testReadOnly<Mutex, Locker>()`
    - `testWriteOnly<Mutex, Locker>()`
  - Compatibility helpers:
    - `LockerWrapper<T>` adapts std lock guards (reference-taking) to pointer-taking Qt-style constructor pattern.
    - `QRecursiveReadWriteLock` sets `QReadWriteLock(Recursive)`.
    - `Recursive<T,N>` recursively nests lockers to simulate recursive depth (1/2/32 in rows).
  - Baseline stub:
    - `FakeLock` for near-no-lock baseline (used in uncontended/readOnly, not writeOnly).
- **Configuration / feature gating**:
  - `std::shared_mutex` rows only when `__cpp_lib_shared_mutex`.
  - `std::shared_timed_mutex` rows only when `__cpp_lib_shared_timed_mutex`.
  - `__has_include(<shared_mutex>)` guards header inclusion.
- **Dependencies**:
  - Qt: `QtCore`, `QTest`, `QThread`, `QReadWriteLock`, `QMutex`, `QHash`, `QString`.
  - C++ stdlib: `mutex`, optional `shared_mutex`, `vector`, `unique_ptr`.
- **Integration role**:
  - Provides comparative perf data for Qt lock implementations vs std primitives under different contention patterns:
    - uncontended lock/unlock overhead
    - concurrent read workload (`global_hash.contains`)
    - concurrent write workload (`global_string = s`)
- **Risks / interpretation caveats**:
  - Not a pure lock benchmark: includes `QString::number(i)` per iteration (outside lock but still affects total timing and cache behavior).
  - Shared globals (`global_hash`, `global_string`) can introduce memory/cache effects beyond lock cost.
  - Thread creation/start/join occurs inside `QBENCHMARK` block, so measured time includes thread lifecycle overhead, not only critical sections.
  - `FakeLock` baseline writes through `volatile int*` and is not equivalent to real synchronization semantics.
  - Recursive locker composition via templates may stress inlining/code size differently across compilers, affecting comparability.
- **Study notes**:
  - Data-driven rows are the core extension point for adding new mutex/locker types.
  - Best read as *relative trend* benchmark under this harness, not as absolute lock latency in isolation.


