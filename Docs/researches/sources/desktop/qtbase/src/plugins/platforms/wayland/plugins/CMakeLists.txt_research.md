# Research: sources/desktop/qtbase/src/plugins/platforms/wayland/plugins/CMakeLists.txt

Source group: `group-014612-a05bab2d4dc5`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/desktop/qtbase/src/plugins/platforms/wayland/plugins/CMakeLists.txt`

### Purpose
Top-level CMake entry for Wayland platform plugin subcomponents in `qtbase`. It controls which plugin subdirectories are built.

### Important symbols / configuration
- `add_subdirectory(hardwareintegration)`: always included.
- `if(TARGET Qt::WaylandClient) ... endif()`: conditional gate.
- Inside the gate:
  - `add_subdirectory(decorations)`
  - `add_subdirectory(shellintegration)`

Key behavior: `decorations` and `shellintegration` are only configured when the CMake target `Qt::WaylandClient` exists.

### Dependencies
- Build-time dependency on CMake target availability:
  - Requires `Qt::WaylandClient` target for client-side Wayland plugins.
- Unconditional dependency on `hardwareintegration` subproject.

### Integration role
Acts as a routing layer in Qt’s Wayland plugin tree:
- Ensures hardware integration plugins are always part of this platform plugin build path.
- Prevents client-only plugin directories from being added in configurations lacking Wayland client support.

### Risks / edge cases
- If `Qt::WaylandClient` is unexpectedly missing, `decorations` and `shellintegration` silently won’t build, potentially causing missing runtime features.
- Build diagnostics for “why a plugin is absent” depend on understanding this conditional target check.

### Study notes
- Trace where `Qt::WaylandClient` is defined/exported to understand feature enablement conditions.
- Review subdirectory `CMakeLists.txt` files for each plugin group to map concrete plugin targets and install outputs.


