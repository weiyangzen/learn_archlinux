# Research: sources/desktop/qtbase/tests/auto/testlib/selftests/watchdog/tst_watchdog.cpp

Source group: `group-016561-e5c292723df4`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/desktop/qtbase/tests/auto/testlib/selftests/watchdog/CMakeLists.txt`

**Purpose**
- Defines the `watchdog` selftest executable for Qt TestLib’s watchdog behavior validation.

**Important symbols / configuration**
- `qt_internal_add_executable(watchdog ...)`
  - `NO_INSTALL`: test binary is build-only, not installed.
  - `EXCEPTIONS`: enables exception support for this target.
  - `OUTPUT_DIRECTORY ${CMAKE_CURRENT_BINARY_DIR}`: keeps test artifact in local test build dir.
  - `SOURCES tst_watchdog.cpp`
  - `LIBRARIES Qt::Test`: links against Qt Test framework.
- `qt_internal_apply_testlib_coverage_options(watchdog)`: applies TestLib-specific coverage instrumentation/options.

**Dependencies**
- Build-system macros from Qt’s internal CMake infrastructure.
- `Qt::Test` module.

**Integration role**
- Registers a focused selftest target in the TestLib selftests suite; intended to run under Qt’s test harness where watchdog timeout behavior is enforced.

**Risks / caveats**
- Relies on internal CMake APIs (`qt_internal_*`), so reuse outside Qt’s own build system is limited.
- Coverage behavior is macro-driven; debugging coverage differences may require inspecting that macro definition elsewhere.

**Study notes**
- This CMake file is intentionally minimal: all behavioral logic is in `tst_watchdog.cpp`; this file is mostly target wiring.

---

## FILE: `sources/desktop/qtbase/tests/auto/testlib/selftests/watchdog/tst_watchdog.cpp`

**Purpose**
- Negative/self-protection test: verifies that Qt Test watchdog interrupts a test function that exceeds allowed runtime.

**Important symbols / configuration**
- `class tst_Watchdog : public QObject` with one test slot: `delay() const`.
- `qEnvironmentVariableIntValue("QTEST_FUNCTION_TIMEOUT", &ok)`:
  - Reads the same timeout env var the watchdog uses.
- Sleep logic:
  - `QTest::qSleep(5s + (ok && timeout > 0 ? timeout * 1ms : 5min));`
  - If timeout env var is valid/positive, sleeps slightly longer than that timeout.
  - Otherwise sleeps 5 minutes to guarantee overrun in most watchdog-enabled runs.
- `QFAIL("ERROR: this function should be interrupted.")`:
  - Explicit failure if watchdog did not stop execution.
- `QTEST_APPLESS_MAIN(tst_Watchdog)`:
  - App-less test entry point (no GUI app needed).
- Includes generated MOC file: `#include "tst_watchdog.moc"`.

**Dependencies**
- `<QTest>` (Qt Test framework).
- C++ chrono literals (`std::chrono_literals`).

**Integration role**
- Acts as a selftest for Qt Test infrastructure itself, not product functionality.
- Confirms watchdog timeout enforcement path by constructing a deliberate hang/overrun condition.

**Risks / caveats**
- Timing-sensitive: can be flaky on heavily loaded/slow CI if watchdog scheduling or process timing jitter is unusual.
- Behavior depends on external environment variable `QTEST_FUNCTION_TIMEOUT`; absent/misconfigured env alters sleep path.
- Very long fallback sleep (5 min) can be expensive if watchdog is disabled/broken.

**Study notes**
- This test validates interruption semantics indirectly: success is the test function *not* reaching `QFAIL`.
- Useful reference for understanding how Qt Test timeout env config maps into per-function watchdog behavior.

