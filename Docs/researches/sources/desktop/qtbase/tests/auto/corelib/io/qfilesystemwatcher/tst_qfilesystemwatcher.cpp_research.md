# Research: sources/desktop/qtbase/tests/auto/corelib/io/qfilesystemwatcher/tst_qfilesystemwatcher.cpp

Source group: `group-015182-d69d8c01f77f`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE: `sources/desktop/qtbase/tests/auto/corelib/io/qfilesystemwatcher/.gitignore`
- **Purpose**: Ignores the built test binary `tst_qfilesystemwatcher` in this test directory.
- **Important symbols/config**: Single ignore entry: `tst_qfilesystemwatcher`.
- **Dependencies**: Depends on build output naming from Qt test build system.
- **Integration role**: Keeps repo clean during local/CI test builds.
- **Risks**: If binary naming changes, ignore rule may become stale and artifacts could be committed accidentally.
- **Study notes**: Minimal file; useful only for build artifact hygiene.

### FILE: `sources/desktop/qtbase/tests/auto/corelib/io/qfilesystemwatcher/BLACKLIST`
- **Purpose**: Declares known failing/flaky test cases on specific platforms/configs.
- **Important symbols/config**:
  - Sections keyed by test function/data row, e.g. `[signalsEmittedAfterFileMoved]`, `[watchDirectory]`.
  - Platform filters include `windows`, `osx`, `macos arm ci`.
  - Inline bug references: `QTBUG-33574`, `QTBUG-30943`, `QTBUG-102095`, `QTBUG-102096`.
- **Dependencies**: Qt test blacklist mechanism; test names must match runtime test identifiers.
- **Integration role**: Stabilizes CI by suppressing expected failures until bugs are fixed.
- **Risks**:
  - Blacklist can hide regressions if entries outlive the underlying bug.
  - Name drift in test rows/functions can make blacklist ineffective silently.
- **Study notes**: Cross-check blacklist entries against actual test data row names in `tst_qfilesystemwatcher.cpp`.

### FILE: `sources/desktop/qtbase/tests/auto/corelib/io/qfilesystemwatcher/CMakeLists.txt`
- **Purpose**: Defines build setup for the `tst_qfilesystemwatcher` autotest.
- **Important symbols/config**:
  - Standalone guard: `if(NOT QT_BUILD_STANDALONE_TESTS AND NOT QT_BUILDING_QT)`.
  - Standalone setup: `find_package(Qt6BuildInternals REQUIRED COMPONENTS STANDALONE_TEST)`.
  - Test target: `qt_internal_add_test(tst_qfilesystemwatcher SOURCES tst_qfilesystemwatcher.cpp)`.
- **Dependencies**: CMake >= 3.16 in standalone path; Qt internal CMake APIs.
- **Integration role**: Registers this source file as a Qt autotest target usable in full-tree and standalone modes.
- **Risks**: Relies on internal Qt CMake helpers (`qt_internal_add_test`), so portability outside Qt build ecosystem is low.
- **Study notes**: No extra libs listed here; linkage is likely handled by Qt test macros/conventions.

### FILE: `sources/desktop/qtbase/tests/auto/corelib/io/qfilesystemwatcher/tst_qfilesystemwatcher.cpp`
- **Purpose**: Comprehensive regression and behavior test suite for `QFileSystemWatcher` across file, directory, backend, and platform-specific scenarios.
- **Important symbols/config**:
  - Test class: `tst_QFileSystemWatcher` with many slots (`addPath`, `removePaths`, `signalsEmittedAfterFileMoved`, etc.).
  - Internal-only coverage under `#ifdef QT_BUILD_INTERNAL`: backend-forcing tests (`native` vs `poller`) and broader scenario matrix.
  - Timeouts:
    - `nativeEngineTimeout` / `pollingEngineTimeout` tuned per OS (`QNX`, `VxWorks` slower).
  - Backend forcing via object name convention: `"_qt_autotest_force_engine_" + backend`.
  - Helper spy: `FileSystemWatcherSpy` captures timestamped signal traces for diagnostics.
  - Regression helpers/tests tied to Qt bugs: `QTBUG2331`, `QTBUG-33211`, `QTBUG-15255`, others.
  - Platform branches:
    - Windows attribute change test via `SetFileAttributes`.
    - Android current-dir workaround.
    - Darwin-specific wait for atime behavior.
- **Dependencies**:
  - Qt modules/classes: `QTest`, `QFileSystemWatcher`, `QSignalSpy`, `QTemporaryDir/File`, `QDir`, `QEventLoop`, `QTimer`, etc.
  - OS APIs on Windows: `qt_windows.h`, `SetFileAttributes`.
  - Event-loop-driven async testing (`QTRY_COMPARE`, `QTRY_VERIFY`, timers, `processEvents`).
- **Integration role**:
  - Validates watcher semantics for add/remove APIs, non-existent paths, file recreation/removal, directory events, Unicode paths, and race-prone move operations.
  - Acts as regression safety net for platform/backend-specific behavior in Qt Core I/O.
- **Risks**:
  - Flakiness from timing/race conditions (explicitly acknowledged in `removeFileAndUnWatch` with `QSKIP` fallback).
  - Backend/platform divergence may cause intermittent failures and CI-only issues.
  - Some expectations are intentionally loose (e.g., changed signal count `>0 && <3`) indicating nondeterministic platform behavior.
  - Internal-test gating means some backend coverage is absent in non-internal builds.
- **Study notes**:
  - Start with `basicTest()` and `watchDirectory()` to understand core expected semantics.
  - Track object-name backend forcing and blacklist rows together; they define effective CI coverage.
  - `FileSystemWatcherSpy::receivedFilesMessage()` is key for diagnosing temporal ordering issues.


