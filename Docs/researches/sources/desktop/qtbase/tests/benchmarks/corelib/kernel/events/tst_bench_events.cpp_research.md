# Research: sources/desktop/qtbase/tests/benchmarks/corelib/kernel/events/tst_bench_events.cpp

Source group: `group-016891-02ef30df542d`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/desktop/qtbase/tests/benchmarks/corelib/kernel/events/CMakeLists.txt`

**Purpose**
- Declares a Qt benchmark test binary `tst_bench_events` for corelib/kernel event performance measurements.

**Important symbols/configuration**
- `qt_internal_add_benchmark(tst_bench_events ...)` wires this target into Qt’s internal benchmark infrastructure.
- `SOURCES`: `tst_bench_events.cpp`.
- `LIBRARIES`: `Qt::Test` (enables QTest/QBENCHMARK harness).

**Dependencies**
- Build-time dependency on Qt’s internal CMake API and `Qt::Test`.

**Integration role**
- Registers this benchmark in the `qtbase` benchmark suite under corelib/kernel/events, so CI/perf runs can track event dispatch overhead.

**Risks / caveats**
- Uses Qt internal CMake macro (`qt_internal_add_benchmark`), so portability outside Qt’s own build system is limited.

**Study notes**
- This file is minimal; most behavior and risk are in the benchmark source file.

---

## `sources/desktop/qtbase/tests/benchmarks/corelib/kernel/events/tst_bench_events.cpp`

**Purpose**
- Benchmarks several event-path costs in Qt:
- Direct method call baseline (`noEvent`).
- Synchronous dispatch via `QCoreApplication::sendEvent`.
- Asynchronous posting/loop processing via `QCoreApplication::postEvent` with ping-pong objects.

**Important symbols/configuration**
- `PingPong : QObject`
- `setPeer(QObject*)`, `resetCounter()`, overridden `event(QEvent*)`.
- Posts `QEvent::User` back to peer until counter reaches 0, then exits `QTestEventLoop`.
- `EventTester : QObject`
- Overridden `event(QEvent*)` handles only `QEvent::User+1` by calling `foo(int)`.
- `foo(int)` is the non-event baseline target (`bar + 1`).
- `EventsBench : QObject` with `Q_OBJECT` and private benchmark slots:
- `noEvent()`, `sendEvent_data()/sendEvent()`, `postEvent_data()/postEvent()`.
- Data-driven flag `filterEvents` toggles installation of event filters to measure overhead.
- `QBENCHMARK` blocks define measured regions.
- `QTEST_MAIN(EventsBench)` provides test entry point.
- Includes generated MOC: `#include "tst_bench_events.moc"`.

**Dependencies**
- `QtCore` (QObject, QEvent, QCoreApplication).
- `QtTest` (`QBENCHMARK`, `QTest`, `QFETCH`, `QTestEventLoop`, `QVERIFY`).

**Integration role**
- Acts as a microbenchmark inside QtBase performance tests to detect regressions in event dispatch and event-loop handling paths, including event-filter overhead.

**Risks / caveats**
- Benchmark sensitivity to first event-loop run is explicitly noted; first dataset row is a warm-up/comparability workaround.
- Asynchronous benchmark correctness depends on creating events inside `QBENCHMARK`; reuse would cause deleted-event crashes (documented in code comment).
- Uses magic event type `QEvent::User+1`; behavior assumes no conflicting handling in this isolated test object.
- `installEventFilter(this)` relies on default eventFilter behavior from base class; this is intentional overhead measurement but easy to misread.

**Study notes**
- `noEvent` gives a baseline CPU cost for plain call vs event machinery.
- `sendEvent` isolates synchronous dispatch overhead.
- `postEvent` measures queueing + loop processing + object-to-object event chaining.
- Counter-based ping-pong (`100` hops) amortizes setup noise and keeps loop finite.

