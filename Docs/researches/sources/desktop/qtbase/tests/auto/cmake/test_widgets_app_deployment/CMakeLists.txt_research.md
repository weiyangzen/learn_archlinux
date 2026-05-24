# Research: sources/desktop/qtbase/tests/auto/cmake/test_widgets_app_deployment/CMakeLists.txt

Source group: `group-015029-e1144834f2ad`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE: `sources/desktop/qtbase/tests/auto/cmake/test_widgets_app_deployment/CMakeLists.txt`

**Purpose**
- Defines a Qt/CMake auto-test that validates widget app deployment and post-install execution across supported desktop platforms.

**Important symbols/configuration**
- `find_package(Qt6 COMPONENTS REQUIRED Widgets Test)`: requires Qt Widgets + Qt Test.
- `qt6_standard_project_setup()`: applies standard Qt project defaults.
- `create_test_executable(target)`: central helper function to build/install/deploy/test each app target.
- Version gate for CMake `< 3.19`:
  - `qt_add_executable(... MANUAL_FINALIZATION ...)`
  - `qt_finalize_target(...)`
- Target properties:
  - `MACOSX_BUNDLE TRUE`
  - intentionally *not* `WIN32_EXECUTABLE` to preserve stderr visibility.
- Deployment hook:
  - `qt_generate_deploy_app_script(TARGET ... NO_UNSUPPORTED_PLATFORM_ERROR)`
  - installed via `install(SCRIPT ${deploy_script})`.
- Test orchestration:
  - `add_test(install_${target} "${CMAKE_COMMAND}" --install .)`
  - fixture setup/requirement (`deploy_step`) ensures install runs before deployed execution.
  - `run_deployed_${target}` runs installed binary from `CMAKE_INSTALL_PREFIX` working dir.

**Dependencies**
- CMake (min 3.16, behavior branches at 3.19).
- Qt CMake API (`qt_add_executable`, deployment script generation, finalize).
- Platform conditionals for app path construction (`APPLE`, `WIN32`, `UNIX`, `ANDROID`, cross-compiling).

**Integration role**
- Serves as deployment API regression coverage in Qt’s CMake test suite.
- Couples build/install/deploy/runtime checks in one flow, ensuring deployed app can launch with runtime deps.

**Risks**
- Installed binary path is manually constructed; fragile if platform layout rules change.
- Unsupported/new platforms may fail by design (no `installed_app_location` or missing deployed deps).
- Cross-compiling path intentionally excluded on Unix branch, reducing coverage there.
- Runtime behavior can be environment-sensitive (loader search path issues, especially Windows).

**Study notes**
- The fixture pattern (`FIXTURES_SETUP`/`FIXTURES_REQUIRED`) is key to sequencing install vs run tests.
- `NO_UNSUPPORTED_PLATFORM_ERROR` defers unsupported-platform handling from configure-time to test outcomes.
- Comments document Windows DLL search-path pitfall and why working directory is forced.

---

### FILE: `sources/desktop/qtbase/tests/auto/cmake/test_widgets_app_deployment/main.cpp`

**Purpose**
- Minimal Qt Test executable that verifies a deployed Widgets app can create/show an actual GUI window.

**Important symbols/configuration**
- Test class: `test_widgets_app_deployment : public QObject`.
- Test slot: `void canRun();`
- Core check:
  - constructs `QMainWindow`
  - `mw.show()`
  - `QVERIFY(QTest::qWaitForWindowActive(&mw));`
- `QTEST_MAIN(...)` generates `main()` and test harness.
- `#include "main.moc"` enables moc-generated metaobject code for `Q_OBJECT`.

**Dependencies**
- `QtTest/qtest.h` for test framework and `qWaitForWindowActive`.
- `QtWidgets/qmainwindow.h` for GUI object creation.

**Integration role**
- Runtime validation endpoint for the CMake deployment flow: if dependencies are not deployed correctly, this GUI activation check should fail.

**Risks**
- GUI activation can be flaky in constrained/headless CI environments.
- Timing/window-manager differences may affect `qWaitForWindowActive`.
- Does not verify deeper functionality beyond basic launch + window activation.

**Study notes**
- This is intentionally a smoke test, not functional UI coverage.
- Success indicates both executable startup and at least basic Qt Widgets runtime availability after deployment.

