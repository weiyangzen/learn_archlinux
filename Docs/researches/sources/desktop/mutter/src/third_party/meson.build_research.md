# Research: sources/desktop/mutter/src/third_party/meson.build

Source group: `group-011710-adc3ab92569b`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/desktop/mutter/src/third_party/meson.build`

### Purpose
Builds and wires a bundled third-party `xcursor` static library into Mutter’s overall dependency graph, so code in the repo can consume Xcursor functionality without relying on a separately installed shared library target at this build point.

### Important Symbols / Configuration
- `xcursor_sources`: source/header list for the local third-party component.
- `xcursor_includes = include_directories('xcursor')`: exposes local include path.
- `xcursor_static_lib = static_library('xcursor', ...)`:
  - Uses `mutter_c_args` for compile flags consistency with the rest of Mutter.
  - `dependencies: [glib_dep]` ties compilation/link requirements to GLib.
  - `install: false` keeps it as an internal build artifact.
- `xcursor_static_dep = declare_dependency(...)`:
  - Encapsulates include dirs + link target + sources for downstream targets.
- `mutter_deps += [xcursor_static_dep]`: injects this dependency into Mutter’s aggregate dependency list.

### Dependencies
- Explicit: `glib_dep`.
- Implicit build-system coupling: `mutter_c_args`, `mutter_deps` must already be defined upstream in Meson scope.
- File-level dependency: `xcursor/xcursor.c`, `xcursor/xcursor.h`.

### Integration Role
Acts as a bridge from third-party code to the main build: it normalizes local Xcursor as a Meson dependency object and appends it to global `mutter_deps`, making it available wherever that aggregate is consumed.

### Risks
- Potential symbol/behavior drift if bundled `xcursor` diverges from system/libXcursor expectations.
- Static linking can increase binary size and complicate duplicate symbol scenarios if another Xcursor implementation is linked elsewhere.
- `sources` inside `declare_dependency` may cause wider source propagation than needed depending on consumer usage patterns.

### Study Notes
- Confirm where `mutter_deps` is consumed to identify actual link targets impacted.
- Check whether other parts of the build also link a system Xcursor to rule out duplication/conflicts.
- Trace `mutter_c_args` origin for security/optimization flags inherited by third-party code.

