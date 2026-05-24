# Research: sources/desktop/qtbase/tests/benchmarks/corelib/kernel/qwineventnotifier/tst_bench_qwineventnotifier.cpp

Source group: `group-016900-de3c23b79ab6`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/desktop/qtbase/tests/benchmarks/corelib/kernel/qwineventnotifier/CMakeLists.txt`

**Purpose**
- Declares a Qt benchmark target `tst_bench_qwineventnotifier` for the `QWinEventNotifier` benchmark test.

**Important symbols/configuration**
- `qt_internal_add_benchmark(...)`: Qt-internal helper to register/build a benchmark executable.
- `SOURCES`: only `tst_bench_qwineventnotifier.cpp`.
- `LIBRARIES`: links `Qt::Test` (QTest benchmark/test framework).

**Dependencies**
- Build-system dependency on Qt’s internal CMake API.
- Runtime/test dependency transitively driven by `Qt::Test` and source includes (Core + Windows APIs in cpp).

**Integration role**
- Wires this benchmark into QtBase’s benchmark suite (`tests/benchmarks/corelib/kernel/...`), enabling automated benchmark build/run in CI or local test runs.

**Risks**
- Uses internal Qt CMake macro; portability of this CMake file depends on Qt’s own build environment (not generic CMake).
- Benchmark is Windows-focused (from source), so cross-platform execution relevance is limited.

**Study notes**
- If tracing benchmark registration patterns across QtBase, compare with sibling benchmark `CMakeLists.txt` files using `qt_internal_add_benchmark` for consistency.

---

### `sources/desktop/qtbase/tests/benchmarks/corelib/kernel/qwineventnotifier/tst_bench_qwineventnotifier.cpp`

**Purpose**
- Benchmarks event-delivery behavior for many `QWinEventNotifier` instances under different “wave” fan-out patterns and notifier counts.

**Important symbols/configuration**
- `tst_QWinEventNotifier`:
  - `waves_data()`: defines parameter matrix.
  - `waves()`: benchmark body.
- `EventsFactory`:
  - Constructor creates `HANDLE` events (`CreateEvent`) and one `QWinEventNotifier` per event.
  - Activation lambda: `ResetEvent`, decrement shared iteration counter, quit `QEventLoop` at zero, otherwise trigger next event (`SetEvent` ring).
  - `stop` signal disables all notifiers post-run.
  - `run()`: seeds initial active events according to `numberOfWaves`, then enters `eventLoop.exec()`.
- Benchmark parameters:
  - `waves ∈ {1,3,10}`
  - `notifiers ∈ {10,100,1000}`
  - `iterations = 100000`
- Timing:
  - Uses `QElapsedTimer`; prints elapsed seconds via `qDebug`.

**Dependencies**
- Qt: `QTest`, `QObject`, `QEventLoop`, `QVector`, `QElapsedTimer`, `QWinEventNotifier`.
- Windows API: `CreateEvent`, `SetEvent`, `ResetEvent`, `CloseHandle`, `HANDLE` (`qt_windows.h`).

**Integration role**
- Serves as a platform-specific microbenchmark in Qt Core kernel benchmark coverage, focused on Windows handle-notification path and scaling characteristics.

**Risks**
- Windows-only API usage; non-Windows build/run likely excluded externally.
- Shared `numberOfIterations` decremented from multiple notifier callbacks; assumes single-threaded event-loop callback execution context.
- No explicit timeout in `eventLoop.exec()`; logic bugs could hang benchmark.
- Event cleanup relies on destructor; early termination paths still need object lifetime to complete.

**Study notes**
- The workload is a token-passing ring across notifiers; “waves” controls concurrent starting points.
- `offset += qMax(1, numberOfNotifiers / numberOfWaves)` spreads initial triggers across notifier index space.
- `emit factory.stop()` happens after timing; disables notifiers after loop completion to avoid further activations during teardown.

