# Research: sources/desktop/qtbase/tests/auto/testlib/selftests/eventloop/tst_eventloop.cpp

Source group: `group-016513-61a678b66195`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/desktop/qtbase/tests/auto/testlib/selftests/eventloop/CMakeLists.txt`

**Purpose**
- Defines the `eventloop` selftest executable for Qt TestLib, focused on event-loop behavior tests.

**Important symbols / configuration**
- `qt_internal_add_executable(eventloop ...)`
  - `NO_INSTALL`: test binary is build-only.
  - `EXCEPTIONS`: exceptions enabled for this target.
  - `OUTPUT_DIRECTORY ${CMAKE_CURRENT_BINARY_DIR}`: keeps output local to this test build dir.
  - `SOURCES tst_eventloop.cpp`
  - `LIBRARIES Qt::Test`: links Qt test framework.
- `qt_internal_apply_testlib_coverage_options(eventloop)`: applies coverage instrumentation/options used by TestLib selftests.

**Dependencies**
- Build-time Qt internal CMake functions/macros.
- Link dependency on `Qt::Test`.

**Integration role**
- Registers a selftest in QtBase’s TestLib selftest suite; this is infrastructure wiring for running `tst_eventloop.cpp`.

**Risks**
- Uses internal CMake APIs (`qt_internal_*`), so portability outside Qt’s build system is low.
- If coverage macro behavior changes, test instrumentation/output may differ without source changes.

**Study notes**
- This file is minimal; most behavior is in `tst_eventloop.cpp`.
- Useful as a template for other TestLib selftests with single-source executables.

---

### `sources/desktop/qtbase/tests/auto/testlib/selftests/eventloop/tst_eventloop.cpp`

**Purpose**
- Verifies `QTestEventLoop` and `QTRY_*` behavior, especially that event-loop pumping still works in `cleanup()` after test failure or skip (explicitly references `QTBUG-104441`).

**Important symbols / logic**
- `class tst_EventLoop : QObject`
  - Slots: `cleanup()`, `fail()`, `skip()`, `pass()`.
  - State guard: `m_inTestFunction` tracks whether previous test properly reached cleanup.
- `class DeferredFlag : QObject`
  - Models async state change: starts false and flips true via `QTimer::singleShot(50, ...)` when event loop runs.
  - Operators (`bool`, `!`, `==`) support readable assertions.
- `toString(const DeferredFlag&)`
  - Provides custom textual representation for Qt test diagnostics.
- `cleanup()`
  - Two checks:
    1. Direct `QTestEventLoop::instance().enterLoop(100ms)` must timeout normally and allow timer to fire.
    2. `QTRY_VERIFY2(flag, ...)` must also pump until flag becomes true.
  - Resets `m_inTestFunction`.
- `fail()` / `skip()`
  - Mark entering test body and intentionally fail/skip to ensure cleanup still executes properly.
- `pass()`
  - Validates normal event-loop behavior with both singleton and local `QTestEventLoop`.
  - Uses `1ms` then `100ms` loops to show short timeout does not trigger deferred timer, longer one does.

**Dependencies**
- `QTest`, `QTestEventLoop`, `QTimer`, C++ chrono literals (`ms`), `std::exchange`.
- Qt meta-object system (`Q_OBJECT`, moc include).

**Integration role**
- Selftest guarding correctness of Qt’s test framework internals, not application behavior.
- Prevents regressions where cleanup-phase polling/event-loop handling stops after failed/skipped tests.

**Risks**
- Time-based assertions (`50ms`, `100ms`, `1ms`) can be sensitive on heavily loaded/slow CI environments.
- Relies on event-loop scheduling granularity and timer accuracy; flaky timing could produce intermittent failures.
- Global singleton use (`QTestEventLoop::instance()`) may be sensitive if future test harness semantics change.

**Study notes**
- Good reference for how `QTRY_*` depends on event-loop processing.
- Demonstrates a pattern for testing cleanup robustness after `QFAIL`/`QSKIP`.
- `DeferredFlag` is a compact helper for deterministic “event-loop required” state transitions.

