# Research: sources/desktop/qtbase/src/widgets/doc/snippets/cmake-macros/examples.cmake

Source group: `group-014779-49e57299f2d4`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/desktop/qtbase/src/widgets/doc/snippets/cmake-macros/examples.cmake`

**Purpose**
- Documentation snippet file showing canonical CMake usage patterns for Qt Widgets UI code generation.
- Demonstrates migration-style contrast between `qt_wrap_ui` (older pattern) and `qt_add_ui` (target-oriented modern pattern).

**Important symbols / configuration**
- `qt_wrap_ui(SOURCES mainwindow.ui)`: mutates a source list variable with generated UI headers/sources.
- `qt_add_executable(myapp ...)`: creates target used by subsequent UI macro calls.
- `qt_add_ui(myapp SOURCES ...)`: attaches `.ui` processing to a specific target.
- `INCLUDE_PREFIX "src/files"` (and variants like `src/files_1`, `src/files_2`): controls generated include path prefix for `ui_*.h`.
- Multi-UI and multi-directory examples:
  - single call with multiple `.ui` files
  - quoted paths in different folders
  - multiple `qt_add_ui` invocations on one target with different include prefixes.

**Dependencies**
- Requires Qt CMake API/macros (from Qt build tooling, typically Widgets-enabled project).
- Depends on `.ui` files referenced in `SOURCES` and corresponding C++ files that include generated headers.

**Integration role**
- Pairs with `examples.cpp` to show how include directives must match `INCLUDE_PREFIX`.
- Serves as snippet source for Qt docs extraction (`#! [tag] ...` markers).

**Risks / gotchas**
- Include/include-prefix mismatch causes compile-time missing-header errors.
- Reusing target name `myapp` across examples is fine for docs, but not directly copy-paste-safe as a single CMakeLists block.
- Mixed usage of `qt_wrap_ui` and `qt_add_ui` in real projects can create inconsistent build style.

**Study notes**
- Prefer `qt_add_ui` for target-scoped configuration.
- Use `INCLUDE_PREFIX` deliberately to keep generated header include paths stable and readable.
- Snippet tags indicate doc-fragment boundaries, not runnable standalone sections as-is.

---

## FILE: `sources/desktop/qtbase/src/widgets/doc/snippets/cmake-macros/examples.cpp`

**Purpose**
- Companion C++ snippet showing expected `#include` forms for generated `ui_*.h` files under different `qt_add_ui` configurations.

**Important symbols / configuration**
- Includes shown by case:
  - default: `#include "ui_mainwindow.h"`
  - prefixed: `#include "src/files/ui_mainwindow.h"`
  - multiple prefixed widgets: `ui_widget1.h`, `ui_widget2.h`
  - split prefixes: `src/files_1/...` and `src/files_2/...`
- Snippet markers `//! [qt_add_ui_*]` map directly to CMake examples.

**Dependencies**
- Generated headers from `uic` step driven by CMake macros in `examples.cmake`.
- Existing widget headers like `mainwindow.h`.

**Integration role**
- Validates/documentates include-path consequences of CMake-side `INCLUDE_PREFIX`.
- Acts as doc-reference glue between build-system configuration and source-level usage.

**Risks / gotchas**
- If project include dirs or generated-file locations differ, these include lines will fail.
- Duplicate `#include "mainwindow.h"` across snippet blocks is documentation-oriented, not a full translation unit design.

**Study notes**
- Treat include paths here as outputs of build configuration, not arbitrary style choices.
- When debugging UI header resolution, verify `qt_add_ui(... INCLUDE_PREFIX ...)` first, then C++ include strings.

