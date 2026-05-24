# Research: sources/desktop/qtbase/tests/benchmarks/corelib/kernel/qtimer_vs_qmetaobject/tst_qtimer_vs_qmetaobject.cpp

Source group: `group-016898-a09ea85e6a9c`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/desktop/qtbase/tests/benchmarks/corelib/kernel/qtimer_vs_qmetaobject/CMakeLists.txt`
- **Purpose:** Declares a Qt benchmark target named `qtimer_vs_qmetaobject`.
- **Important symbols/config:** Uses `qt_internal_add_benchmark(...)` with source `tst_qtimer_vs_qmetaobject.cpp`, local include dir `.`, and link dependency `Qt::Test`.
- **Dependencies:** Relies on Qt’s internal CMake benchmark helper and the Qt Test module.
- **Integration role:** Wires this benchmark into QtBase’s benchmark test suite so it can be built/run with other corelib kernel benchmarks.
- **Risks:** Minimal file-level risk; most behavior is delegated to Qt’s benchmark macro/tooling.
- **Study notes:** This file is only build plumbing; all benchmark logic and comparators are in the `.cpp` file.

### `sources/desktop/qtbase/tests/benchmarks/corelib/kernel/qtimer_vs_qmetaobject/tst_qtimer_vs_qmetaobject.cpp`
- **Purpose:** Benchmarks queued invocation overhead/latency patterns, comparing `QTimer::singleShot(0, ...)` variants against `QMetaObject::invokeMethod(..., Qt::QueuedConnection)` variants.
- **Important symbols/config:**
  - `INVOKE_COUNT` = `10000` queued invocations per benchmark iteration.
  - Test class `qtimer_vs_qmetaobject` with slots: `bench`, `bench_data`, `benchBackgroundThread`, `benchBackgroundThread_data`.
  - Helper `InvokeCounter` with slot `invokeSlot()` and signal `allInvoked()`.
  - Data row `type` values `0..6` map to 7 invocation strategies.
  - `QBENCHMARK` wraps the measured body.
- **Dependencies:** `QtCore`, `QTest`, `QThread`, `QSignalSpy`; meta-object system (`Q_OBJECT`, signal/slot, `invokeMethod`); event-loop-driven queued delivery.
- **Integration role:** Provides a focused microbenchmark for API/form-choice performance in queued calls on both current thread context (`bench`) and a created worker thread (`benchBackgroundThread`).
- **Risks / caveats:**
  - Results are sensitive to scheduler/event-loop timing and machine load.
  - Fixed timeout `spy.wait(10000)` can cause flaky failures on slow/contended systems.
  - Uses raw pointer capture in lambdas; safe here because completion is awaited before scope exit, but correctness depends on that ordering.
  - `benchBackgroundThread()` calls `bench()` inside `QThread::create`; this mixes benchmark/data-fetch logic with cross-thread execution and may be sensitive to framework thread assumptions.
- **Study notes:**
  - The benchmark measures full enqueue+delivery completion (until `allInvoked`), not just enqueue cost.
  - It contrasts legacy string-based APIs (`SLOT`, method name string) vs pointer-to-member and functor overloads.
  - Includes context-bound and context-free functor `singleShot` forms, useful for understanding object-lifetime/event-targeting overhead differences.

