# Research: sources/desktop/qtbase/tests/auto/cmake/test_QTP0003/CMakeLists.txt

Source group: `group-014933-7df38ddbfad0`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/desktop/qtbase/tests/auto/cmake/test_QTP0003/CMakeLists.txt`

### Purpose
CMake regression/behavior test for Qt CMake policy `QTP0003`, validating how `qt6_add_library()` chooses default library type under different `BUILD_SHARED_LIBS` values and policy states (`unset`, `OLD`, `NEW`).

### Important symbols / configuration
- `find_package(Qt6 COMPONENTS Core REQUIRED)`: ensures Qt6 CMake APIs are available.
- `QT6_IS_SHARED_LIBS_BUILD`: used to compute expected default (`qt_build_type`) when policy is not `NEW`.
- `BUILD_SHARED_LIBS`: toggled `ON/OFF` before each `qt6_add_library(...)`.
- `qt_policy(SET QTP0003 OLD|NEW)`: explicit policy mode switch.
- `qt6_add_library(MyLib* source.cpp)`: six test targets.
- `get_target_property(type <target> TYPE)`: assertion input.
- `message(FATAL_ERROR ...)`: hard fail on mismatch.

### Dependency notes
- Depends on Qt’s CMake functions/macros (`qt6_add_library`, `qt_policy`) from Qt6 package.
- Uses standard CMake target type property `TYPE`.

### Integration role
- Part of `qtbase/tests/auto/cmake` policy test coverage.
- Confirms compatibility behavior:
  - Unset / `OLD`: target type should follow Qt build type (`QT6_IS_SHARED_LIBS_BUILD`), not `BUILD_SHARED_LIBS`.
  - `NEW`: target type should follow current `BUILD_SHARED_LIBS`.

### Risks / edge cases
- Assertions rely on exact `TYPE` string values (`SHARED_LIBRARY`, `STATIC_LIBRARY`).
- Assumes `qt6_add_library()` default-type semantics are stable and fully represented by `QT6_IS_SHARED_LIBS_BUILD` + policy.
- Only checks target metadata, not link/runtime behavior.

### Study notes
- This test encodes migration semantics for `QTP0003`: `NEW` aligns with standard CMake `BUILD_SHARED_LIBS`; legacy modes preserve Qt-build-driven defaulting.
- Useful reference when diagnosing unexpected static/shared output in Qt-based CMake projects.

---

## FILE: `sources/desktop/qtbase/tests/auto/cmake/test_QTP0003/source.cpp`

### Purpose
Minimal compilation unit used only to satisfy `qt6_add_library(...)` source requirements.

### Important symbols / configuration
- Defines trivial class `Noop {}`.
- No Qt headers, APIs, or runtime logic.

### Dependency notes
- No direct code-level dependencies.
- Indirectly participates in targets created by CMake test.

### Integration role
- Acts as a neutral source payload so the test focuses strictly on CMake policy/type resolution, not C++ behavior.

### Risks / edge cases
- Practically none; intentionally inert.

### Study notes
- Typical “dummy source” pattern in build-system tests to isolate configuration semantics from implementation details.

