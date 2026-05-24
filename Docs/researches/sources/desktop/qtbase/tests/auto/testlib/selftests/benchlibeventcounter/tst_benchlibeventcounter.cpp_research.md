# Research: sources/desktop/qtbase/tests/auto/testlib/selftests/benchlibeventcounter/tst_benchlibeventcounter.cpp

Source group: `group-016499-3538633f7428`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/desktop/qtbase/tests/auto/testlib/selftests/benchlibeventcounter/CMakeLists.txt`

### Purpose
Builds the `benchlibeventcounter` selftest benchmark executable for Qt TestLib performance validation.

### Important Symbols / Configuration
- `qt_internal_add_executable(benchlibeventcounter ...)`
  - `NO_INSTALL`: test binary is not installed.
  - `EXCEPTIONS`: enables exception support for this target.
  - `OUTPUT_DIRECTORY ${CMAKE_CURRENT_BINARY_DIR}`: keeps artifact in local test build dir.
  - `SOURCES tst_benchlibeventcounter.cpp`: single-source benchmark test.
  - `LIBRARIES Qt::Test`: links Qt Test framework.
- `qt_internal_apply_testlib_coverage_options(benchlibeventcounter)`
  - Applies internal coverage instrumentation/options expected by Qt’s test infra.

### Dependencies
- Qt internal CMake API (`qt_internal_add_executable`, coverage helper).
- `Qt::Test` module.

### Integration Role
Part of `qtbase/tests/auto/testlib/selftests`; integrates into Qt’s automated selftest suite to benchmark TestLib’s event counting behavior under controlled conditions.

### Risks
- Uses Qt internal CMake functions; portability outside Qt’s build system is low.
- Coverage options may affect benchmark timing characteristics if enabled in profiling/coverage builds.

### Study Notes
- This is infrastructure glue; benchmark semantics live entirely in `tst_benchlibeventcounter.cpp`.
- Useful entry point when tracing how this selftest is registered in larger Qt test runs.

---

## FILE: `sources/desktop/qtbase/tests/auto/testlib/selftests/benchlibeventcounter/tst_benchlibeventcounter.cpp`

### Purpose
Implements a microbenchmark that exercises native-event filtering repeatedly, with `-eventcounter` enabled, to measure TestLib event-counter overhead across different event volumes.

### Important Symbols / Configuration
- `class TestEventDispatcher : public QAbstractEventDispatcher`
  - Stub dispatcher overriding core virtuals to avoid real/spontaneous event handling.
  - `processEvents(...)` returns `false`; most registration APIs are no-ops.
  - Windows-specific stubs for `QWinEventNotifier` methods under `Q_OS_WIN`.
- `class tst_BenchlibEventCounter : public QObject`
  - Test slots:
    - `events_data()`: defines `eventCount` dataset (`0` … `100000`).
    - `events()`: fetches `eventCount` and runs loop inside `QBENCHMARK`.
- `events()` benchmark body:
  - Gets dispatcher via `QAbstractEventDispatcher::instance()`.
  - Calls `ed->filterNativeEvent("", 0, 0)` `eventCount` times per iteration.
- `main(...)`
  - Appends `"-eventcounter"` to argv before `QCoreApplication` construction.
  - Instantiates `TestEventDispatcher dispatcher;` before app creation.
  - Executes test via `QTest::qExec`.

### Dependencies
- Qt Core: `QCoreApplication`, `QAbstractEventDispatcher`.
- Qt Test: `QTest`, `QBENCHMARK`, data-driven test macros.
- Optional Windows API bridge: `QWinEventNotifier`.
- C++ STL: `std::vector<const char*>` for argv mutation.

### Integration Role
Acts as a self-contained performance regression probe inside Qt TestLib selftests, specifically focused on event-counter path cost during native event filtering.

### Risks
- Dispatcher substitution is implicit: object is created, but no explicit `QCoreApplication::setEventDispatcher(...)` call is shown. Correctness depends on Qt internal dispatcher selection/lifecycle behavior.
- Benchmarking `filterNativeEvent("", 0, 0)` with null pointers measures a synthetic path; may not represent realistic native-event payload costs.
- `const_cast<char**>` on vector-backed argv is common in Qt tests but requires care; relies on contiguous storage and stable lifetime.
- Large case (`100000`) can amplify noise from non-benchmark overhead if environment is not isolated.

### Study Notes
- Key intent is isolation: custom dispatcher minimizes unrelated event traffic.
- `-eventcounter` flag is central; investigate Qt TestLib argument handling to understand exactly what instrumentation is activated.
- If extending this test, keep deterministic/no-op dispatcher behavior to preserve comparability across runs.

