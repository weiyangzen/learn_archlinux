# Research: sources/desktop/qtbase/tests/auto/testlib/selftests/sleep/CMakeLists.txt

Source group: `group-016550-849b97101983`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/desktop/qtbase/tests/auto/testlib/selftests/sleep/CMakeLists.txt`

### Purpose
Defines the `sleep` selftest executable in Qt TestLib’s selftests suite and applies test coverage-related build options.

### Important symbols / configuration
- `qt_internal_add_executable(sleep ...)`
  - `NO_INSTALL`: test binary is build-only, not installed.
  - `EXCEPTIONS`: exceptions enabled for this target.
  - `OUTPUT_DIRECTORY ${CMAKE_CURRENT_BINARY_DIR}`: keeps artifact local to this test dir.
  - `SOURCES tst_sleep.cpp`
  - `LIBRARIES Qt::Test Qt::CorePrivate`
- `qt_internal_apply_testlib_coverage_options(sleep)`: applies Qt-internal coverage instrumentation/options for this test target.

### Dependencies
- Build-system-side: Qt internal CMake API (`qt_internal_add_executable`, coverage helper).
- Link-time: `Qt::Test`, `Qt::CorePrivate`.

### Integration role
- Registers one selftest binary (`sleep`) under `tests/auto/testlib/selftests`.
- Connects the test source to Qt’s internal test infrastructure and coverage pipeline.

### Risks
- Uses Qt internal CMake functions and `Qt::CorePrivate`; external/non-Qt-internal builds may not replicate this setup.
- Coverage options may affect timing-sensitive tests if instrumentation overhead is significant.

### Study notes
- This file is intentionally minimal: target declaration + coverage hook.
- The only runtime behavior is in `tst_sleep.cpp`; this file controls build/link semantics.

---

## `sources/desktop/qtbase/tests/auto/testlib/selftests/sleep/tst_sleep.cpp`

### Purpose
Validates timing behavior of `QTest::qSleep(...)` and `QTest::qWait(...)` in Qt TestLib using elapsed-time assertions.

### Important symbols / configuration
- Test class: `tst_Sleep : QObject` with private slots:
  - `sleep()`
  - `wait()`
- `using namespace std::chrono_literals;` enables literals like `10ms`, `1s`.
- `sleep()`:
  - `MarginForError = 10ms`.
  - Calls:
    - `QTest::qSleep(100)` (int overload)
    - `QTest::qSleep(1s)`
    - `QTest::qSleep(10s)`
  - Asserts with `QCOMPARE_GT(t.durationElapsed(), expected - margin)`.
- `wait()`:
  - Calls `QTest::qWait(1/10/100/1000)`.
  - Uses cumulative elapsed timer and checks monotonic lower bounds:
    - `>= 1ms`, `>= 11ms`, `>= 111ms`, `>= 1111ms`.
- `QTEST_MAIN(tst_Sleep)` provides test entry point.
- `#include "tst_sleep.moc"` for MOC-generated metaobject code.

### Dependencies
- Public Qt APIs: `QCoreApplication`, `QElapsedTimer`, `QTest`.
- Chrono literals from C++ standard library.
- Optional UNIX-only includes (`qcore_unix_p.h`, `qsystemdetection.h`, `<time.h>`) are present but unused in current code path.

### Integration role
- Part of Qt’s selftest suite ensuring fundamental timing helpers (`qSleep`, `qWait`) behave as expected.
- Serves as regression coverage for duration overloads and minimum-wait guarantees.

### Risks
- Timing tests are inherently environment-sensitive (scheduler jitter, CI load, virtualization).
- Assertions mostly use lower bounds with small margins; can still be flaky on heavily loaded/low-resolution timer environments.
- UNIX-private header inclusion without use may increase maintenance noise or fragility if private headers move.

### Study notes
- `sleep()` validates each call against an absolute threshold from test start; because elapsed time is cumulative, later assertions are naturally easier to satisfy (they include previous waits).
- `wait()` intentionally checks cumulative totals (`1`, then `1+10`, then `+100`, then `+1000`), confirming additive delay behavior rather than isolated per-call latency.
- `QCOMPARE_GT` vs `QCOMPARE_GE` usage reflects intended strictness differences between `qSleep` and `qWait` checks here.

