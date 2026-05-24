# Research: sources/desktop/qtbase/tests/auto/cmake/test_plugin_deployment/CMakeLists.txt

Source group: `group-014972-1ee3eaab55eb`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/desktop/qtbase/tests/auto/cmake/test_plugin_deployment/CMakeLists.txt`

**Purpose**
- Defines an auto-test project that verifies Qt plugin deployment for an installed test app, including deployment-script generation and post-install execution checks.

**Important symbols/configuration**
- `find_package(Qt6 REQUIRED COMPONENTS Core Test)` plus conditional `Gui` on `WIN32`/`APPLE` path logic.
- `create_test_executable(target)` centralizes build/install/test wiring.
- `qt_add_executable(...)` with CMake `<3.19` compatibility (`MANUAL_FINALIZATION` + `qt_finalize_target`).
- `MACOSX_BUNDLE TRUE` ensures app-bundle behavior on macOS.
- Explicit `install(TARGETS ...)` for app and `MyLib` (platform/static-build specific).
- `qt_generate_deploy_app_script(TARGET ... NO_UNSUPPORTED_PLATFORM_ERROR)` generates deploy step without configure-time hard failure on unsupported platforms.
- CTest fixtures:
- `install_<target>` sets `FIXTURES_SETUP deploy_step`.
- `run_deployed_<target>` requires `deploy_step`.

**Dependencies**
- Internal subdir dependency: `add_subdirectory(mylib)` and link to `MyLib`.
- Qt targets: `Qt::Test`, optionally `Qt::Gui` (explicitly linked to force deployment behavior).
- Deployment tools implied via Qt deploy script (e.g., `macdeployqt`/`windeployqt` behavior noted in comments).

**Integration role**
- Acts as deployment-validation harness in Qt’s CMake auto-tests.
- Ensures installation + deployed runtime dependencies are validated by actually running the installed binary, not just building it.

**Risks / edge cases**
- `installed_app_location` is manually constructed; fragile when adding new platforms/layout changes.
- Unsupported platforms may fail later at test runtime rather than configure stage (intentional via `NO_UNSUPPORTED_PLATFORM_ERROR`).
- Deployment success may vary with shared vs static Qt builds; static path includes manual `MyLib` installation branch.
- Working directory handling is critical on Windows to avoid false positives from local DLL pickup.

**Study notes**
- Good reference for CTest fixture sequencing of install-then-run workflows.
- Shows practical deploy-test design: validate deployed artifact from install prefix, not build tree.
- Comments document known behavior gaps in deploy tools for non-Qt dependencies.

## `sources/desktop/qtbase/tests/auto/cmake/test_plugin_deployment/main.cpp`

**Purpose**
- Runtime test binary that checks whether plugin deployment succeeded by verifying GIF image format support.

**Important symbols/configuration**
- Test class: `test_plugin_deployment : QObject`.
- Slot: `loadsTheRightPlugins()`.
- Probe API: `getSupportedImageFormats()` from `mylib/mylib.h`.
- Assertion logic: fail with `QFAIL(...)` if `"gif"` is missing; logs formats via `qDebug()`.
- Harness macro: `QTEST_MAIN(test_plugin_deployment)`.

**Dependencies**
- `MyLib` helper API (`mylib/mylib.h`) for image format enumeration.
- Qt Test framework (`<QtTest/qtest.h>`).
- Indirect dependency on deployed image format plugins (notably `qgif`).

**Integration role**
- Serves as the executable launched by the CMake/CTest deployment flow.
- Converts deployment correctness into a concrete runtime signal: plugin actually loadable in installed environment.

**Risks / edge cases**
- Test is tightly coupled to presence of GIF plugin; environment/builds excluding GIF support will fail.
- Diagnoses deployment failure symptomatically; root cause (missing plugin path, missing module deploy, loader issue) is external to this file.
- Behavior depends on platform-specific deploy tooling and install layout established in CMake.

**Study notes**
- Minimal but effective deployment smoke test pattern: assert one known plugin capability.
- Logging supported formats helps triage deployment/runtime plugin path issues quickly.

