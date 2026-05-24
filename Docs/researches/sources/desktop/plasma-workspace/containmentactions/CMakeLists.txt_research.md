# Research: sources/desktop/plasma-workspace/containmentactions/CMakeLists.txt

Source group: `group-012509-a0b43ec834f6`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/desktop/plasma-workspace/containmentactions/CMakeLists.txt`

### Purpose
Defines the set of containment action plugins to build in this `plasma-workspace` area by delegating to child directories.

### Important Symbols / Configuration
- `add_subdirectory(contextmenu)`
- `add_subdirectory(switchdesktop)`
- `add_subdirectory(switchactivity)`
- `add_subdirectory(paste)`
- `add_subdirectory(switchwindow)`
- `add_subdirectory(applauncher)`

These are CMake build graph entries; each subdirectory is expected to provide its own `CMakeLists.txt` and plugin target definition.

### Dependencies
- Build-time dependency on each listed subdirectory existing and being CMake-valid.
- Implicit dependency on the parent/project-level CMake configuration that discovers and installs these plugin targets.

### Integration Role
Acts as the aggregation point for containment action modules. It determines which action plugins are included in the workspace build and therefore available at runtime in Plasma containment interactions.

### Risks
- Missing/renamed subdirectory breaks configure step.
- Ordering is usually non-functional, but hidden cross-directory assumptions could make failures non-obvious.
- Adding/removing entries here directly changes feature surface (available actions), which may cause behavioral regressions if not coordinated with packaging/tests.

### Study Notes
- Next step is reviewing each child directory’s `CMakeLists.txt` and plugin metadata to map target names, install paths, and runtime plugin IDs.
- Check whether any options/feature flags gate these subdirectories elsewhere in parent CMake files.

