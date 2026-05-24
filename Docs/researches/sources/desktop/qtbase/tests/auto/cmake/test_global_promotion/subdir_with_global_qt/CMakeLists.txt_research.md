# Research: sources/desktop/qtbase/tests/auto/cmake/test_global_promotion/subdir_with_global_qt/CMakeLists.txt

Source group: `group-014958-824096574bf9`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/desktop/qtbase/tests/auto/cmake/test_global_promotion/subdir_with_global_qt/CMakeLists.txt`

### Purpose
This test subdirectory validates Qt CMake target promotion behavior when `QT_PROMOTE_TO_GLOBAL_TARGETS` is enabled inside a nested scope. It builds a small static library and links it to `Qt6::Gui` to confirm globally promoted Qt targets are visible and usable.

### Important symbols / configuration
- `message(STATUS ...)`: emits entry/exit logs for test traceability.
- `file_path` + `file(GENERATE ...)`: generates a minimal source file (`lib.cpp`) in the binary dir with `int foo() { return 42; }`.
- `add_library(lib_global_qt STATIC ...)`: creates the local test library target.
- `set(QT_PROMOTE_TO_GLOBAL_TARGETS ON)`: key behavior switch; Qt targets become globally available across directory scopes.
- `find_package(Qt6 REQUIRED COMPONENTS Gui)`: resolves Qt and `Gui` component; fails configure if unavailable.
- `target_link_libraries(lib_global_qt PRIVATE Qt6::Gui)`: verifies the promoted Qt target can be linked.

### Dependencies
- CMake with `file(GENERATE)` and modern target usage.
- Qt 6 package config files discoverable by CMake.
- Qt `Gui` component specifically required.

### Integration role
- Part of `qtbase` CMake auto-tests (`test_global_promotion`).
- Exercises interaction between local project targets and globally promoted Qt targets, especially name/scope shadowing semantics noted in comments.

### Risks / edge cases
- Behavior depends on Qt’s promotion mechanism; regressions in scoping rules could make this fail subtly.
- If Qt discovery paths are misconfigured, configure fails at `find_package`.
- Generated source path is build-dir-specific; unusual multi-config or custom binary-dir setups could expose path-related issues.

### Study notes
- Key concept: “promotion to global” changes where imported Qt targets are visible, not user target creation itself.
- The comment about shadowing implies test intent around precedence between existing local names and newly global Qt targets.
- Useful file to inspect alongside sibling test dirs that keep promotion local/off for contrast.

