# Research: sources/desktop/qtbase/tests/auto/corelib/io/qstandardpaths/tst_qstandardpaths.cpp

Source group: `group-015234-8eb5c198462e`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE: `sources/desktop/qtbase/tests/auto/corelib/io/qstandardpaths/CMakeLists.txt`

- **Purpose:** Defines and registers the `tst_qstandardpaths` Qt auto-test target.
- **Important symbols/configuration:**
  - Standalone guard: `if(NOT QT_BUILD_STANDALONE_TESTS AND NOT QT_BUILDING_QT)` sets `cmake_minimum_required(3.16)`, `project(...)`, and `find_package(Qt6BuildInternals ... STANDALONE_TEST)`.
  - `qt_internal_add_test(tst_qstandardpaths ...)` compiles `tst_qstandardpaths.cpp`, links `Qt::CorePrivate`, and sets test data.
  - `qt_internal_extend_target(... CONDITION boot2qt DEFINES SKIP_FINDEXECUTABLE)` injects compile-time skip behavior for executable lookup tests on boot2qt.
- **Dependencies:** CMake, Qt6 build internals, Qt private core test infra (`Qt::CorePrivate`), Qt internal CMake functions.
- **Integration role:** Build-system entry point that wires the source test into QtBase’s corelib/io auto-test suite and controls platform/profile-specific behavior via compile definitions.
- **Risks:** `SKIP_FINDEXECUTABLE` under `boot2qt` reduces coverage; private-module linkage (`Qt::CorePrivate`) couples test to internal APIs/build rules.
- **Study notes:** This file is thin but critical for conditional test behavior; the `SKIP_FINDEXECUTABLE` define directly maps to `QSKIP` logic in the C++ test.

---

### FILE: `sources/desktop/qtbase/tests/auto/corelib/io/qstandardpaths/tst_qstandardpaths.cpp`

- **Purpose:** Comprehensive regression/behavior test for `QStandardPaths` across platforms, focusing on default/custom paths, test mode remapping, executable discovery, runtime dir validation, and path sanitization.
- **Important symbols/configuration:**
  - `MaxStandardLocation = QStandardPaths::GenericStateLocation` and `enumNames[...]` table must stay synchronized (explicit comment warns this).
  - `Q_XDG_PLATFORM` macro gates Unix/XDG-specific tests (`Q_OS_UNIX` excluding macOS/Android/OHOS).
  - Environment mutators:
    - `setCustomLocations()` and `setDefaultLocations()` manage `XDG_*` vars.
    - `updateRuntimeDir()` / `clearRuntimeDir()` manage `XDG_RUNTIME_DIR`.
  - Data-driven tests:
    - `testFindExecutable_data()` and `testCustomRuntimeDirectory_data()` add platform-specific rows.
    - `RuntimeDirSetup` uses function-pointer lambdas returning `std::optional<QString>`.
  - Runtime-dir fallback logic in `fallbackXdgRuntimeDir()` uses user identity (`getpwuid/geteuid`) except OHOS special-case.
  - RAII env restore in `EnvVarRestorer` reduces cross-test leakage for runtime-dir tests.
- **Dependencies:**
  - Qt: `QStandardPaths`, `QTest`, `QCoreApplication`, `QDir`, `QFile`, `QFileInfo`, `QTemporaryDir`, `QRegularExpression`, `QSysInfo`, etc.
  - Platform APIs:
    - Windows: `Wow64DisableWow64FsRedirection`.
    - Unix: `unistd.h`, `pwd.h`, `stat`.
    - Android: private JNI helper include and Android-specific executable-link skip logic.
  - Conditional feature dependency: `QT_CONFIG(regularexpression)` for cleanup test.
- **Integration role:** Validates contract-level behavior of `QStandardPaths` used broadly by Qt apps/libraries; catches platform regressions in path resolution, env var handling, and security-sensitive runtime directory rules.
- **Risks:**
  - High environment sensitivity: many tests mutate global env vars and process cwd; failures can cascade if cleanup paths are interrupted.
  - Brittle message assertions: exact warning-text matching (`QTest::ignoreMessage`) may break on wording changes.
  - Platform fragility: assumptions about `/usr/share`, `/bin/sh`, permissions, ownership, sandbox constraints (OHOS/Android/WASM), and non-root execution.
  - Coverage gaps by design: boot2qt `SKIP_FINDEXECUTABLE`, INTEGRITY/OHOS skips, root-user skips.
  - Potential crash risk if user lookup failed in fallback path (`getpwuid` dereference assumptions).
- **Study notes:**
  - Good reference for XDG semantics and Qt test mode behavior (`~/.qttest` remapping).
  - Demonstrates robust QTest patterns: row-based scenario modeling + expected warning interception.
  - Highlights security posture for `RuntimeLocation`: must be real directory, non-symlink, owner-matched, `0700`-style permissions.
  - Shows intended invariant: desktop-style writable paths should use `/` separators even on Windows-facing platforms.

