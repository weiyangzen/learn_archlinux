# Research: sources/desktop/qtbase/tests/auto/tools/windeployqt/tst_windeployqt.cpp

Source group: `group-016662-6a96efd90d2d`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/desktop/qtbase/tests/auto/tools/windeployqt/CMakeLists.txt`

- **Purpose**: Entry CMake for the `tst_windeployqt` auto-test; wires subprojects for a test app and the actual test executable.
- **Important configuration/symbols**:
  - Guard block: when not in full Qt build (`NOT QT_BUILD_STANDALONE_TESTS AND NOT QT_BUILDING_QT`), it bootstraps standalone mode.
  - `cmake_minimum_required(VERSION 3.16)` and `project(tst_windeployqt LANGUAGES CXX)`.
  - `find_package(Qt6BuildInternals REQUIRED COMPONENTS STANDALONE_TEST)` provides Qt test build internals in standalone context.
  - `add_subdirectory(testapp)` and `add_subdirectory(test)` define the two build units.
- **Dependencies**:
  - CMake 3.16+.
  - `Qt6BuildInternals` package with `STANDALONE_TEST`.
  - Local subdirs `testapp/` and `test/`.
- **Integration role**:
  - Bridges Qt’s in-tree and standalone test build flows with one file.
  - Ensures the test app exists as an artifact consumed by `tst_windeployqt.cpp`.
- **Risks**:
  - If `Qt6BuildInternals` or `STANDALONE_TEST` is unavailable, standalone test configuration fails early.
  - Implicit reliance on correct subdir structure.
- **Study notes**:
  - This file is orchestration-only; behavior details live in `testapp` and `test` subdirectories.

## FILE: `sources/desktop/qtbase/tests/auto/tools/windeployqt/tst_windeployqt.cpp`

- **Purpose**: Functional test for `windeployqt` on Windows: verifies `--help`, deploys `testapp.exe`, then confirms it runs without Qt on `PATH`.
- **Important symbols/configuration**:
  - `msgProcessError(...)`: formats rich diagnostics (program, args, error string, stdio).
  - `runProcess(...)`: reusable process launcher with env/working-dir/timeout/stdout/stderr capture.
  - Test class `tst_windeployqt` slots:
    - `initTestCase()`: locates `windeployqt` and test app binary via `QStandardPaths::findExecutable` and `QFINDTESTDATA`.
    - `help()`: asserts `windeployqt --help` succeeds and emits stdout.
    - `deploy()`: runs deployment, rewrites `PATH`, writes local `qt.conf`, executes deployed app.
  - Uses Windows-style `PATH` separator `;` and `testapp.exe`.
  - `qt.conf` content: `[Paths]` with `Prefix = .` to force local plugin resolution.
- **Dependencies**:
  - QtCore (`QProcess`, `QProcessEnvironment`, `QLibraryInfo`, file/path utilities).
  - QtTest framework (`QVERIFY`, `QTEST_MAIN`).
  - External tool: `windeployqt` must be installed/discoverable.
  - Built artifact: `testapp.exe` under test data dir.
- **Integration role**:
  - End-to-end validation that deployment output is self-contained, not accidentally running with host Qt runtime.
  - Protects `windeployqt` behavior used by Windows Qt app packaging workflows.
- **Risks / fragility**:
  - **Likely bug**: `runProcess` checks `process.exitCode() != QProcess::NormalExit`; `NormalExit` is an `ExitStatus` enum, so success should be compared to `0`. This can misclassify normal nonzero/zero semantics.
  - PATH sanitization removes entries containing `\lib`, which may over-remove unrelated paths and can be environment-sensitive.
  - Hardcoded Windows assumptions (`.exe`, `;`, `\lib`) reduce portability; intended for Windows but brittle if run elsewhere.
  - Timeout constants (5s/10s/20s) may flake on slow CI.
  - If Qt bin path is not removed (`newPath == origPath`), test only warns, reducing strictness.
- **Study notes**:
  - Good example of “black-box deploy verification” pattern: deploy artifact, isolate runtime environment, execute binary.
  - Error-reporting helper is reusable test infrastructure style worth mirroring in other process-driven tests.

