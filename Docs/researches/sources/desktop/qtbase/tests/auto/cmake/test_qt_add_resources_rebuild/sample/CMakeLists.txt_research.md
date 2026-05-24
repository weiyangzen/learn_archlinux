# Research: sources/desktop/qtbase/tests/auto/cmake/test_qt_add_resources_rebuild/sample/CMakeLists.txt

Source group: `group-014979-d97cfea534e6`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/desktop/qtbase/tests/auto/cmake/test_qt_add_resources_rebuild/sample/CMakeLists.txt`

### Purpose
Minimal CMake/Qt6 test project for `qt_add_resources` rebuild behavior, specifically validating a prior bug where resource dependency handling used only an order-only target dependency instead of the actual generated file dependency.

### Important symbols / configuration
- `project(sample LANGUAGES CXX)`: defines a tiny C++ test project.
- `find_package(Qt6 REQUIRED COMPONENTS Core)`: pulls Qt Core and CMake Qt APIs.
- `file(GENERATE OUTPUT "${source}" CONTENT "int main() { return 0; }")`: creates `main.cpp` at configure/generate time.
- `qt_add_executable(${PROJECT_NAME} ${source})`: target under test.
- Custom translation-like pipeline:
  - `input = ${CMAKE_SOURCE_DIR}/input.ts`
  - `output = ${CMAKE_BINARY_DIR}/output.qm`
  - `add_custom_command(OUTPUT output COMMAND cmake -E copy input output DEPENDS input)`
- Critical test hook:
  - `set_source_files_properties("${output}" PROPERTIES _qt_resource_target_dependency "output_target")`
  - `add_custom_target(output_target DEPENDS "${output}")`
- Resource inclusion:
  - `qt_add_resources(${PROJECT_NAME} "res" PREFIX "/" BASE "${CMAKE_CURRENT_BINARY_DIR}" FILES "${output}")`
- Build result reporting:
  - `all_built` target writes `$<TARGET_FILE:sample>` to `targets.txt`.
  - `add_dependencies(all_built sample)` ensures post-link ordering.

### Dependencies
- CMake >= 3.16.
- Qt6 Core package and Qt CMake functions (`qt_add_executable`, `qt_add_resources`).
- Built-in CMake command runner (`cmake -E copy`, `cmake -E echo`).

### Integration role
Part of QtBase auto tests under `test_qt_add_resources_rebuild`. It acts as a child sample project driven by a parent test harness that inspects timestamps and rebuild behavior via `targets.txt`, ensuring resource changes propagate correctly to rebuild/link steps.

### Risks / edge cases
- Uses `_qt_resource_target_dependency`, an internal/private-style property; behavior may be version-sensitive.
- `file(GENERATE)` output in binary dir can hide source-level change tracking nuances.
- `cmake -E copy` preserves simple dependency semantics but may not model real `lupdate/lrelease` complexity.
- Relies on timestamp-based validation; can be flaky on coarse timestamp filesystems.

### Study notes
- Core regression intent: verify file-level dependency from generated `.qm` into Qt resource compilation path.
- The comment documents historical failure mode and expected corrected behavior.
- Good reference for testing CMake custom command outputs consumed by `qt_add_resources`.

---

## FILE: `sources/desktop/qtbase/tests/auto/cmake/test_qt_add_resources_rebuild/sample/input.ts`

### Purpose
Dummy source input file for the custom command that produces `output.qm`.

### Important symbols / configuration
- Content is a single token: `bonk` (non-structured placeholder).

### Dependencies
- Consumed by `add_custom_command(... DEPENDS "${input}")` in the sample `CMakeLists.txt`.

### Integration role
Acts as the dependency trigger: modifying this file should force regeneration of `output.qm`, then resource recompilation/relink behavior in the sample target.

### Risks / edge cases
- Not a valid TS translation file; acceptable only because test logic copies bytes and does not parse format.
- Minimal content may limit realism but improves deterministic rebuild testing.

### Study notes
- This file’s sole value is dependency invalidation in the build graph, not translation correctness.

