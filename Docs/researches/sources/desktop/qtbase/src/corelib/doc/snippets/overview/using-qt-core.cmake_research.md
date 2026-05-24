# Research: sources/desktop/qtbase/src/corelib/doc/snippets/overview/using-qt-core.cmake

Source group: `group-014154-deb461553227`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE: `sources/desktop/qtbase/src/corelib/doc/snippets/overview/using-qt-core.cmake`

**Purpose**
- Minimal CMake snippet showing how to consume Qt Core in a project.

**Important symbols / configuration**
- `find_package(Qt6 REQUIRED COMPONENTS Core)`
  - Requests Qt 6 package discovery.
  - `REQUIRED` makes configuration fail immediately if not found.
  - `COMPONENTS Core` limits discovery to the Core module.
- `target_link_libraries(mytarget PRIVATE Qt6::Core)`
  - Links target `mytarget` against imported target `Qt6::Core`.
  - `PRIVATE` means usage requirements are not propagated to dependents.

**Dependencies**
- CMake with Qt 6 package config files available (`Qt6Config.cmake` and Core component metadata).
- A previously defined target named `mytarget`.

**Integration role**
- Canonical “getting started” example for Qt Core linkage in CMake-based builds.
- Demonstrates modern imported-target usage rather than manual include/link path management.

**Risks / caveats**
- Fails if Qt 6 is not installed or `CMAKE_PREFIX_PATH`/toolchain paths do not expose Qt.
- Hard requirement on Qt 6 (not Qt 5 compatible as written).
- `PRIVATE` may be wrong if `mytarget` is a library exposing Qt Core types in public headers (would likely need `PUBLIC`).

**Study notes**
- This is intentionally minimal and omits target creation and project setup context.
- Good reference point for comparing module linkage patterns (`Qt6::Gui`, `Qt6::Network`, etc.) in other snippets.

