# Research: sources/desktop/qtbase/tests/auto/testlib/selftests/crashes/tst_crashes.cpp

Source group: `group-016507-5abd0f1692ec`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/desktop/qtbase/tests/auto/testlib/selftests/crashes/CMakeLists.txt`

- **Purpose:** Defines the `crashes` selftest executable for Qt TestLib crash-behavior validation.
- **Important symbols/configuration:**
  - `qt_internal_add_executable(crashes ...)`
  - `NO_INSTALL` keeps it test-only (not installed as product artifact).
  - `EXCEPTIONS` explicitly enables exception support for this target.
  - `OUTPUT_DIRECTORY ${CMAKE_CURRENT_BINARY_DIR}` places binary in the local test build dir.
  - `SOURCES`: `tst_crashes.cpp` plus shared helper `../../../../shared/disablecoredumps.cpp`.
  - `LIBRARIES`: links `Qt::Test`.
  - `qt_internal_apply_testlib_coverage_options(crashes)` applies Qt’s internal test coverage settings.
- **Dependencies:** Qt internal CMake APIs, `Qt::Test`, and a shared source utility (`disablecoredumps.cpp`).
- **Integration role:** Part of QtBase TestLib selftests; provides a deliberately crashing binary likely used by higher-level selftest harness logic.
- **Risks:** Internal CMake macros (`qt_internal_*`) are not generic/public API; relative shared-source path is brittle if directory layout changes.
- **Study notes:** Check sibling selftest launchers that execute this binary and assert crash semantics; inspect `disablecoredumps.cpp` for platform-specific crash/core-dump handling.

## FILE: `sources/desktop/qtbase/tests/auto/testlib/selftests/crashes/tst_crashes.cpp`

- **Purpose:** Implements a test executable whose single test slot intentionally crashes.
- **Important symbols/configuration:**
  - `class tst_Crashes : public QObject` with private slot `void crash();`
  - `QTEST_MAIN(tst_Crashes)` generates Qt Test entry point.
  - `tst_Crashes::crash()` dereferences invalid non-null memory (`i[1] = 1` on `int *i = 0`) to force a fault.
  - `QT_WARNING_PUSH / QT_WARNING_DISABLE_GCC("-Warray-bounds") / QT_WARNING_POP` suppresses compile-time warning around intentional UB.
  - Platform include guard: `Q_OS_WIN` uses `qt_windows.h`; otherwise includes `<sys/resource.h>`.
- **Dependencies:** QtCore (`QCoreApplication` include via test main path), Qt Test (`<QTest>`), OS headers for platform-specific build compatibility.
- **Integration role:** Serves as the crash target binary in TestLib selftests; likely invoked externally to verify framework behavior on abnormal termination.
- **Risks:** Intentional undefined behavior and process crash; unsuitable for normal test runs unless isolated by harness. Platform/compiler differences may affect exact signal/termination mode.
- **Study notes:** The non-zero dereference comment is key: it avoids null-page special handling on some systems. Verify how parent selftests classify expected failures (SIGSEGV/SIGILL/exit code) per platform.

