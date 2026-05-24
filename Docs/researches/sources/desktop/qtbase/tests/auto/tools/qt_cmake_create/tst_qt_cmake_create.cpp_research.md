# Research: sources/desktop/qtbase/tests/auto/tools/qt_cmake_create/tst_qt_cmake_create.cpp

Source group: `group-016628-db137a667069`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/desktop/qtbase/tests/auto/tools/qt_cmake_create/CMakeLists.txt`

### Purpose
Defines the Qt auto-test target `tst_qt_cmake_create`, including test data packaging and standalone-test bootstrap logic when not building inside full Qt.

### Important symbols / configuration
- `if(NOT QT_BUILD_STANDALONE_TESTS AND NOT QT_BUILDING_QT)`: fallback path for standalone execution.
- `cmake_minimum_required(VERSION 3.16)` / `project(...)`: local project setup only in standalone mode.
- `find_package(Qt6BuildInternals REQUIRED COMPONENTS STANDALONE_TEST)`: pulls Qt internal test infra.
- `file(GLOB_RECURSE test_data_glob ... testdata/*)`: collects all test fixtures recursively.
- `qt_internal_add_test(tst_qt_cmake_create ... TESTDATA ${test_data})`: registers the test binary and bundles fixture data.

### Dependencies
- Qt internal CMake API: `qt_internal_add_test`.
- `Qt6BuildInternals` package for standalone mode.
- Files under `testdata/` must exist and match test expectations.

### Integration role
Bridges source test code + fixture assets into Qt’s test framework so CI/local runs can execute `tst_qt_cmake_create` with required sample projects.

### Risks
- `GLOB_RECURSE` may silently include unintended files or miss expected behavior when fixture layout changes.
- Reliance on Qt internal CMake macros makes this non-portable outside Qt build conventions.

### Study notes
- Pair with `tst_qt_cmake_create.cpp` to understand exactly how each fixture directory is consumed.
- If adding new fixture projects, this CMake file usually needs no manual edit due to recursive glob.

---

## FILE: `sources/desktop/qtbase/tests/auto/tools/qt_cmake_create/tst_qt_cmake_create.cpp`

### Purpose
End-to-end test for `qt-cmake-create` tool: runs the tool on fixture projects, checks success/failure cases, and verifies generated `CMakeLists.txt` content against expected output.

### Important symbols / configuration
- Test class: `tst_qt_cmake_create : QObject` with slots:
  - `initTestCase()`: discovers tool path + shell + `cmake`; skips if cmake missing.
  - `init()`: per-row fixture setup (fresh project dir + copies test files).
  - `generatingCMakeLists_data()`: defines table rows for pass/fail scenarios.
  - `generatingCMakeLists()`: executes tool and validates outputs.
- State:
  - `m_testWorkDir` defaulted to `qApp->applicationDirPath()`.
  - `m_shell`/`m_cmd` platform-specific (`cmd.exe` + `.bat` on Windows, `/bin/sh` + binary elsewhere).
- Data matrix:
  - Pass types: `cpp`, `proto`, `qml`, `qrc`, `ui`.
  - Fail type: `ui_only`.
  - Varies invocation style via `workDir` (run inside project dir vs passing project path arg).
- Output verification:
  - Requires exit code match with `expectPass`.
  - For pass: compares SHA-1 hashes of normalized line endings (`\r\n` → `\n`) between actual and `.expected`.

### Dependencies
- Qt modules: `QtTest`, `QtCore` (`QProcess`, `QDir`, `QFile`, `QStandardPaths`, `QLibraryInfo`, `QCryptographicHash`).
- External runtime tooling:
  - `qt-cmake-create` installed in Qt `BinariesPath`.
  - `cmake` available in `PATH`.
- Fixture files in `testdata/<type>_project`.

### Integration role
Validates the developer-facing Qt tooling pipeline: ensures `qt-cmake-create` behavior is stable across project archetypes and invocation modes, catching regressions in generated build files.

### Risks
- Uses `waitForFinished()` without explicit timeout; hangs are possible if subprocess stalls.
- Hash-only comparison confirms exact bytes but gives low-debug diagnostics on mismatch.
- Test work dir under application dir may interact with permissions/environment quirks.
- Fixture copy uses only `QDir::Files` (non-recursive), so nested fixture structures would be ignored.

### Study notes
- Useful pattern for cross-platform CLI testing in Qt (`QProcess` + table-driven rows + fixture staging).
- `ui_only` encodes an intentional unsupported/invalid scenario; treat as behavior contract.
- If extending tool features, add new fixture dirs + expected outputs and rows in `generatingCMakeLists_data()`.

