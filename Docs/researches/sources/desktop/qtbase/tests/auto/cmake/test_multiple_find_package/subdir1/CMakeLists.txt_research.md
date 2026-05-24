# Research: sources/desktop/qtbase/tests/auto/cmake/test_multiple_find_package/subdir1/CMakeLists.txt

Source group: `group-014968-19ce82c16f32`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/desktop/qtbase/tests/auto/cmake/test_multiple_find_package/subdir1/CMakeLists.txt`

### Purpose
Defines a small CMake test target in `subdir1` that independently locates Qt Core and builds an executable (`exe2`) from a shared source file. This appears aimed at validating behavior around multiple `find_package` calls across subdirectories.

### Important symbols / configuration
- `find_package(Qt6Core REQUIRED)`
  - Requires Qt 6 Core package to be discoverable at configure time.
- `add_executable(exe2 "${CMAKE_CURRENT_SOURCE_DIR}/../main.cpp")`
  - Builds `exe2` using `main.cpp` from the parent directory via a relative path.
- `target_link_libraries(exe2 Qt::Core)`
  - Links imported Qt target `Qt::Core` to `exe2`.

### Dependencies
- CMake with Qt package config support.
- Qt 6 Core development package exporting `Qt::Core`.
- Parent-level source file: `../main.cpp`.

### Integration role
- Acts as one subdirectory participant in a broader CMake auto-test (`test_multiple_find_package`), likely checking that repeated or distributed Qt package discovery/linking works correctly per subproject scope.

### Risks / fragility
- Relative source reference (`../main.cpp`) is brittle if directory layout changes.
- Hard requirement (`REQUIRED`) causes immediate configure failure when Qt6Core is unavailable, which is expected for strict CI tests but not flexible.
- Assumes `Qt::Core` imported target name remains stable (standard in Qt6, but still an external contract).

### Study notes
- Useful minimal example of modern Qt/CMake linking via imported targets.
- Good file to compare with sibling subdirs in the same test to understand multi-`find_package` interactions and CMake scoping behavior.

