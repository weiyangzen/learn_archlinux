# Research: sources/desktop/qtbase/tests/auto/cmake/test_global_promotion/subdir_with_local_qt/CMakeLists.txt

Source group: `group-014959-6555cc2d8af4`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/desktop/qtbase/tests/auto/cmake/test_global_promotion/subdir_with_local_qt/CMakeLists.txt`

### Purpose
Defines a CMake test subdirectory that creates a small static library and links it to a *locally found* Qt target (`Qt6::Gui`) to validate directory-scope behavior in Qt/CMake package discovery and target promotion.

### Important symbols / configuration
- `message(STATUS "...")`: Emits entry/exit markers for test-log traceability.
- `set(file_path "${CMAKE_CURRENT_BINARY_DIR}/lib.cpp")`: Places generated source in the build tree, not source tree.
- `file(GENERATE OUTPUT ... CONTENT ...)`: Generates `lib.cpp` with `int foo() { return 42; }`.
- `add_library(lib_local_qt STATIC "${file_path}")`: Creates test static lib.
- `find_package(Qt6 REQUIRED COMPONENTS Gui)`: Resolves Qt6 with `Gui` in this directory scope.
- `target_link_libraries(lib_local_qt PRIVATE Qt6::Gui)`: Confirms linkability to the resolved local Qt target.

### Dependencies
- CMake features: `file(GENERATE)`, target-based linking.
- External package: Qt6 `Gui` component.
- Parent test harness likely controls broader “global promotion” scenario; this file itself is a scoped subcase.

### Integration role
Acts as a focused fixture inside `test_global_promotion`: it exercises whether Qt targets discovered in a subdirectory remain local/scoped as intended while still enabling successful target linkage.

### Risks / edge cases
- Requires Qt6 `Gui`; configuration fails immediately if unavailable (`REQUIRED`).
- Uses generated source in binary dir; if generator behavior differs across CMake versions, test sensitivity may increase.
- Scope assumptions depend on surrounding test layout; isolated reading cannot confirm parent-directory assertions.

### Study notes
- This file is intentionally minimal: one generated function, one static target, one Qt component.
- Key research angle is *scope semantics* of `find_package(Qt6 ...)` in nested CMake directories, not runtime behavior.

