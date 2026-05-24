# Research: sources/desktop/qtbase/tests/auto/cmake/test_plugin_shared_static_flavor.cmake

Source group: `group-014900-dae338a9ed84`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/desktop/qtbase/tests/auto/cmake/CMakeLists.txt`

**Purpose**
- Top-level driver for QtBase’s CMake usage test suite.
- Verifies Qt’s exported CMake API/macros across many scenarios: module discovery, automoc/uic/rcc flows, plugins, deployment, Android packaging/signing, and negative (expected-fail) cases.

**Important symbols / configuration**
- Core setup: `cmake_minimum_required(3.16)`, `enable_testing()`, `project(cmake_usage_tests)`.
- Package gates:
  - Required: `Core Network Xml Sql Test TestInternalsPrivate`
  - Optional: `DBus Gui Widgets PrintSupport OpenGL Concurrent`
- Capability flags derived from targets: `NO_GUI`, `NO_DBUS`, `NO_WIDGETS`, `NO_OPENGL`.
- Platform/CI guards with early `return()`:
  - Prefix in-tree install mismatch case (`QT_REPO_MODULE_VERSION`, `QT_WILL_INSTALL` warning).
  - Cross-compiling to Linux/Boot2Qt disabled unless override flag.
  - WoA cross-compiling disabled.
  - iOS: only limited build coverage, then return.
  - Android branch has dedicated test path and returns after Android-specific tests.
- Uses Qt internal test macros heavily:
  - `_qt_internal_test_expect_pass/fail/build_fail`
  - `_qt_internal_add_qmake_test`
  - `_qt_internal_test_module_includes`
- Includes `test_plugin_shared_static_flavor.cmake` and `add_subdirectory(RunCMake)` to extend coverage.

**Dependencies**
- Qt CMake package config must be discoverable (`find_package(Qt6 ...)`).
- Relies on `_Qt6CTestMacros` include path and internal helper functions.
- Environment/tool dependencies vary by branch:
  - Android signing env vars and host tools.
  - `zipinfo` for `test_android_aar`.
  - CTest/CMake command invocations for nested build-and-test flows.

**Integration role**
- Acts as the orchestration layer for the entire `tests/auto/cmake` subtree.
- Encodes expected behavior matrix per OS/toolchain/build mode (shared/static, host/target, cross/native).
- Provides regression coverage for Qt’s CMake-facing developer experience and packaging/deployment helpers.

**Risks / fragility**
- Many platform-specific skips can hide regressions outside tested CI lanes.
- Heavy dependence on internal macros/variables means refactors in Qt test infra can silently break many cases.
- Cross-compilation and deployment behavior is brittle (documented Boot2Qt/rpath-link issue, CI buffering workaround, openSUSE skip).
- Some tests rely on version/tool quirks (e.g., comments around CMake behavior changes and minimum versions).

**Study notes**
- Read this file as a policy matrix: first understand gating/returns, then grouped test clusters.
- Differentiate test intent categories:
  - Expected pass (functional)
  - Expected build fail (diagnostic contract)
  - Expected runtime fail/pass by platform support.
- Follow included modules (`Qt6CTestMacros`, `RunCMake`, plugin flavor include) to trace macro semantics and per-test implementation.

---

### `sources/desktop/qtbase/tests/auto/cmake/test_plugin_shared_static_flavor.cmake`

**Purpose**
- Focused test registration for plugin target type resolution under explicit and implicit plugin flavor settings.

**Important symbols / configuration**
- Registers three pass tests for `test_plugin_shared_static_flavor`:
  - Explicit `STATIC` -> expect `STATIC_LIBRARY`.
  - Explicit `SHARED` -> expect `MODULE_LIBRARY`.
  - Empty `PLUGIN_OPTIONS` -> expect derived type from `QT6_IS_SHARED_LIBS_BUILD`.
- Key variables:
  - `QT6_IS_SHARED_LIBS_BUILD`
  - `expected_plugin_target_type`
  - Build options passed via `-DPLUGIN_OPTIONS` and `-DEXPECTED_PLUGIN_TARGET_TYPE`.

**Dependencies**
- Depends on `_qt_internal_test_expect_pass` macro being available from the parent CMake context.
- Depends on the underlying `test_plugin_shared_static_flavor` test project honoring the two `-D...` parameters.

**Integration role**
- Modular extension included by the main `CMakeLists.txt`; isolates plugin flavor logic from the larger test orchestration.
- Validates that default plugin type computation stays consistent with Qt shared/static build mode.

**Risks / fragility**
- If Qt’s plugin target policy changes (or test project logic changes), expectations here can become stale quickly.
- Implicit/default-case check (`PLUGIN_OPTIONS=`) is sensitive to global build-type detection correctness.

**Study notes**
- This file is a compact contract for plugin linkage semantics; useful starting point for plugin-CMake regressions.
- Cross-check with plugin creation macros/tests in `test_plugin_shared_static_flavor` project to confirm assertion mechanism.

