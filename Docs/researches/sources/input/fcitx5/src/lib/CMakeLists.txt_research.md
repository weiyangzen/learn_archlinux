# Research: sources/input/fcitx5/src/lib/CMakeLists.txt

Source group: `group-022566-087f6ef7a9a0`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/input/fcitx5/src/lib/CMakeLists.txt`

### Purpose
Top-level library build dispatcher for `src/lib` in fcitx5. It organizes which library subcomponents are built and conditionally includes Wayland-specific code.

### Important Symbols / Configuration
- `add_subdirectory(fcitx-utils)`
- `add_subdirectory(fcitx-config)`
- `add_subdirectory(fcitx)`
- `if (WAYLAND_FOUND) ... add_subdirectory(fcitx-wayland) ... endif()`
- Key gate: `WAYLAND_FOUND` (expected to be set by earlier CMake detection logic outside this file).

### Dependencies
- Hard dependencies (always included): `fcitx-utils`, `fcitx-config`, `fcitx`.
- Optional dependency path: `fcitx-wayland` only when Wayland support is detected.
- Implicit dependency on upstream CMake checks that define `WAYLAND_FOUND`.

### Integration Role
Acts as the composition point for the core `lib` tree:
- Ensures base libraries are always part of the build.
- Adds platform-specific integration (`fcitx-wayland`) without forcing it on non-Wayland systems.
- Keeps platform branching centralized at a high level rather than scattering conditionals in each submodule.

### Risks / Fragility
- If `WAYLAND_FOUND` is mis-detected upstream, Wayland code may be unintentionally skipped or forced.
- Subdirectory ordering may matter if later dirs assume targets/macros from earlier dirs.
- No explicit diagnostics here for Wayland-off cases; troubleshooting depends on parent CMake logs.

### Study Notes
- Trace where `WAYLAND_FOUND` is set (`find_package`/feature options in parent CMake files).
- Inspect each subdirectory’s `CMakeLists.txt` to map target names and linkage graph.
- Verify whether `fcitx` or other modules conditionally link to Wayland targets, to detect hidden ordering constraints.

