# Research: sources/desktop/qtbase/tests/auto/tools/macdeployqt/tst_macdeployqt.cpp

Source group: `group-016564-af6a53540230`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## [sources/desktop/qtbase/tests/auto/tools/macdeployqt/CMakeLists.txt](/home/sansha/Github/learn_archlinux/sources/desktop/qtbase/tests/auto/tools/macdeployqt/CMakeLists.txt)
- **Purpose:** Defines the `tst_macdeployqt` auto-test target for Qt’s `macdeployqt` tool.
- **Important symbols/configuration:**
  - Conditional standalone setup:
    - `if(NOT QT_BUILD_STANDALONE_TESTS AND NOT QT_BUILDING_QT)` then sets `cmake_minimum_required(3.16)`, `project(...)`, and `find_package(Qt6BuildInternals ... STANDALONE_TEST)`.
  - `qt_internal_add_test(tst_macdeployqt SOURCES tst_macdeployqt.cpp)`.
- **Dependencies:** Qt internal CMake API (`qt_internal_add_test`), `Qt6BuildInternals` for standalone test mode.
- **Integration role:** Bridge between Qt’s test infra and the C++ test implementation; ensures this test can build both inside Qt and in standalone test contexts.
- **Risks:** Relies on internal Qt build macros/components; less reusable outside Qt build internals.
- **Study notes:** This file is intentionally minimal; most behavior and platform gating is in the `.cpp` test logic.

## [sources/desktop/qtbase/tests/auto/tools/macdeployqt/tst_macdeployqt.cpp](/home/sansha/Github/learn_archlinux/sources/desktop/qtbase/tests/auto/tools/macdeployqt/tst_macdeployqt.cpp)
- **Purpose:** End-to-end functional test for macOS deployment via `macdeployqt`, including build, deploy, and runtime verification that Qt libs are loaded from the app bundle.
- **Important symbols/configuration:**
  - `Q_LOGGING_CATEGORY(lcTests, "qt.tools.tests")` for debug logging.
  - Global tool/temp paths: `g_temporaryDirectory`, `g_macdeployqtBinary`, `g_qmakeBinary`, `g_makeBinary`, `g_installNameToolBinary`.
  - Core helpers:
    - `runProcess(...)`: shared process runner with env/working-dir/timeout/output capture.
    - `build(...)`: builds test apps from `source_<name>` into temporary `build_<name>`.
    - `deploy(...)`: invokes `macdeployqt` on `<name>.app`.
    - `runVerifyDeployment(...)`: runs app with `DYLD_PRINT_LIBRARIES=true` and asserts loaded libs do not start with Qt install prefix (`QLibraryInfo::PrefixPath`).
  - Test slots:
    - `initTestCase`, `cleanupTestCase`, `basicapp`, `plugins_data`, `plugins`.
- **Dependencies:**
  - Qt modules: `QtTest`, `QtCore` (`QProcess`, `QTemporaryDir`, `QLibraryInfo`, `QStandardPaths`, logging).
  - External tools/runtime: `xcode-select`, `make`, `install_name_tool`, `qmake`, `macdeployqt`.
  - macOS dynamic loader diagnostics via `DYLD_PRINT_LIBRARIES`.
- **Integration role:** Validates packaging correctness of `macdeployqt` against real built test apps (basic + plugin cases like sqlite/tls), serving as regression coverage for deployment behavior.
- **Risks:**
  - **Potential exit-code check bug:** `process.exitCode() != QProcess::NormalExit` compares int exit code against an exit-status enum; works only if enum value `NormalExit` is `0`, but semantics are unclear and brittle.
  - `#else` `runProcess` stub (no-process config) appears to use duplicate parameter names (`arguments`), likely a compile-time issue if that branch is ever built.
  - Assumes Qt is “not installed in system” when checking loaded libs; environment-dependent false positives/negatives are possible.
  - Uses fixed timeouts (5s/10s/60s), which can be flaky on slow CI.
- **Study notes:**
  - Test data convention is important: source dirs named `source_<name>` with `<name>.pro`.
  - Deployment verification is runtime-based (strong signal) rather than filesystem-only checks.
  - `changeInstallName(...)` exists but is unused in this snippet; likely leftover utility or for future extensions.

