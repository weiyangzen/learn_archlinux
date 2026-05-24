# Research: sources/desktop/qtbase/tests/auto/cmake/test_global_promotion/CMakeLists.txt

Source group: `group-014957-0d2fe934eb18`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/desktop/qtbase/tests/auto/cmake/test_global_promotion/CMakeLists.txt`

### Purpose
Defines a CMake test project (`global_promotion`) that validates **Qt target visibility/promotion across directory scopes**.  
The key assertion is that a target created/found in one child directory (`subdir_with_global_qt`) is linkable from the parent scope.

### Important Symbols / Configuration
- `cmake_minimum_required(VERSION 3.16)`: baseline CMake behavior for the test.
- `project(global_promotion)`: names the test project.
- `add_subdirectory(subdir_with_local_qt)`
- `add_subdirectory(subdir_with_global_qt)`
  - Ordering appears intentional: the second subdir is expected to expose `lib_global_qt`.
- `file(GENERATE OUTPUT "${CMAKE_CURRENT_BINARY_DIR}/main.cpp" CONTENT "int main() { return 0; }")`
  - Generates a trivial source in the build dir.
- `add_executable(exe main.cpp)`: creates test executable.
- `target_link_libraries(exe PRIVATE lib_global_qt)`: core check; proves `lib_global_qt` is visible in parent scope.

### Dependencies
- CMake features: `add_subdirectory`, `file(GENERATE)`, `target_link_libraries`.
- Relies on child CMake logic in:
  - `subdir_with_local_qt`
  - `subdir_with_global_qt`
- Requires `lib_global_qt` to be defined/exported by subdir logic.

### Integration Role
Part of QtBase CMake auto-tests. This file acts as the top-level harness that composes two subdirectory scenarios and validates cross-scope target promotion via a real link step.

### Risks / Fragility
- If `lib_global_qt` naming or export behavior changes in subdirs, this test fails.
- Depends on subdirectory ordering and scoping semantics; refactors in child CMake files may break assumptions.
- Generated `main.cpp` in binary dir is simple but can obscure source provenance during debugging.

### Study Notes
- Focus review on how `subdir_with_global_qt` creates/promotes `lib_global_qt` versus “local” behavior in the other subdir.
- This test is specifically about **scope propagation**, not runtime Qt behavior.

