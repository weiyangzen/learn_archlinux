# Research: sources/desktop/qtbase/tests/auto/cmake/test_versionless_targets/force_on/CMakeLists.txt

Source group: `group-015027-d58cf56a2d98`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE: `sources/desktop/qtbase/tests/auto/cmake/test_versionless_targets/force_on/CMakeLists.txt`

**Purpose**
- Defines a Qt CMake auto-test case that verifies *versionless* Qt target aliases are enabled.
- Confirms both `Qt6::Core` (versioned) and `Qt::Core` (versionless) exist after package discovery.

**Important symbols / configuration**
- `cmake_minimum_required(VERSION 3.16)`: baseline CMake version for the test.
- `set(QT_NO_CREATE_VERSIONLESS_TARGETS OFF)`: explicit opt-in to creating versionless targets.
- `find_package(Qt6Core REQUIRED)`: loads Qt6 Core package and imported targets.
- `if(NOT TARGET ...) message(SEND_ERROR ...)`: hard-fail checks for expected targets.
- `check_versionless_targets()`: additional validation hook (defined elsewhere in the test framework context).

**Dependencies**
- CMake 3.16+.
- Qt6 Core package config files that provide imported targets.
- External test helper macro/function `check_versionless_targets()` from surrounding test infrastructure.

**Integration role**
- Part of `qtbase` CMake target-behavior tests under `test_versionless_targets/force_on`.
- Acts as a focused regression guard for alias target generation when versionless-target creation is forced on.

**Risks / failure modes**
- If `QT_NO_CREATE_VERSIONLESS_TARGETS` is ignored due to ordering or policy changes, `Qt::Core` may be missing.
- Environment/package misconfiguration can cause `find_package(Qt6Core)` or target creation to fail.
- `check_versionless_targets()` availability depends on parent test setup; missing include/context would break this file.

**Study notes**
- The key behavior hinge is variable state *before* `find_package(...)`.
- `SEND_ERROR` indicates configure-time test failure rather than build-time failure.
- Compare with sibling `force_off`/default test variants to understand full versionless-target matrix behavior.

