# Research: sources/desktop/qtbase/src/gui/doc/snippets/overview/using-qt-gui.cmake

Source group: `group-014307-72761c111678`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE: `sources/desktop/qtbase/src/gui/doc/snippets/overview/using-qt-gui.cmake`

**Purpose**
- Minimal CMake usage snippet showing how to consume Qt GUI in a project: discover the Qt6 GUI component and link it to a target.

**Important symbols/configuration**
- `find_package(Qt6 REQUIRED COMPONENTS Gui)`
  - Requires Qt 6 and specifically the `Gui` component at configure time.
- `target_link_libraries(mytarget PRIVATE Qt6::Gui)`
  - Links `Qt6::Gui` to `mytarget` with `PRIVATE` scope (affects this target’s build, not propagated to dependents).

**Dependencies**
- CMake project context with a previously defined target named `mytarget`.
- Qt6 installation/package exports that provide `Qt6::Gui`.

**Integration role**
- Acts as canonical documentation snippet for “using Qt GUI with CMake.”
- Establishes the baseline pattern used by downstream examples/projects integrating Qt GUI.

**Risks / pitfalls**
- Fails if `mytarget` is not defined before `target_link_libraries`.
- Fails configure if Qt6 or the `Gui` component is missing.
- `PRIVATE` linkage may be insufficient if consumers of `mytarget` need transitive GUI usage (would require `PUBLIC` in some designs).

**Study notes**
- This snippet demonstrates modern imported-target usage (`Qt6::Gui`) rather than manual include/lib path handling.
- Good anchor for comparing component-scoped linking patterns across other Qt modules (`Core`, `Widgets`, etc.).

