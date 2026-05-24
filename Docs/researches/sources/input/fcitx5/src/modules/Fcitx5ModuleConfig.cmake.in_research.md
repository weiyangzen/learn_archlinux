# Research: sources/input/fcitx5/src/modules/Fcitx5ModuleConfig.cmake.in

Source group: `group-022591-371e9c609b70`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/input/fcitx5/src/modules/CMakeLists.txt`

### Purpose
Top-level build/packaging entry for Fcitx5 modules. It:
- Adds module subdirectories to the build graph.
- Conditionally includes optional module groups (`dbus`, `wayland`).
- Generates and installs package metadata for downstream consumers (`.cmake` config + `.pc` file).

### Important symbols / configuration
- `add_subdirectory(...)`: registers module subprojects (`xcb`, `notifications`, `emoji`, etc.).
- Feature gates:
  - `if (ENABLE_DBUS)` → include `dbus` module only when DBus support is enabled.
  - `if (WAYLAND_FOUND)` → include `wayland` module only when Wayland dependency is detected.
- `write_basic_package_version_file(...)`: emits `Fcitx5ModuleConfigVersion.cmake` with `AnyNewerVersion` compatibility.
- `configure_file(...)`: templates:
  - `Fcitx5ModuleConfig.cmake.in` → `Fcitx5ModuleConfig.cmake`
  - `Fcitx5Module.pc.in` → `Fcitx5Module.pc`
- `install(FILES ...)` destinations:
  - CMake package files: `${CMAKE_INSTALL_LIBDIR}/cmake/Fcitx5Module` (`COMPONENT Devel`)
  - pkg-config file: `${CMAKE_INSTALL_LIBDATADIR}/pkgconfig`

### Dependencies
- Build-time CMake helpers (e.g., `write_basic_package_version_file`, typically from `CMakePackageConfigHelpers` included elsewhere).
- Conditional external capability flags/variables: `ENABLE_DBUS`, `WAYLAND_FOUND`.
- Version token `@FCITX_VERSION@` must be defined in configure context.

### Integration role
This file is the aggregation point that turns individual module builds into a consumable SDK surface for external projects using either:
- `find_package(Fcitx5Module ...)` (CMake), or
- `pkg-config --cflags Fcitx5Module`.

### Risks
- Optional modules silently omitted if flags are unset/misdetected; downstream expectations may diverge from actual built components.
- Install dir variables (`CMAKE_INSTALL_LIBDIR`, `CMAKE_INSTALL_LIBDATADIR`) must be consistent across distro/toolchain packaging.
- `AnyNewerVersion` is permissive; can allow ABI/API mismatch if versioning policy is not strict.

### Study notes
- Trace each `add_subdirectory` module for per-component exported config files (`Fcitx5Module<name>.cmake`) since `Fcitx5ModuleConfig.cmake.in` expects them.
- Verify where `ENABLE_DBUS` and `WAYLAND_FOUND` are defined (root CMake/config checks).

---

## FILE: `sources/input/fcitx5/src/modules/Fcitx5Module.pc.in`

### Purpose
Template for pkg-config metadata for the public module development interface.

### Important symbols / configuration
- Paths:
  - `prefix=@CMAKE_INSTALL_PREFIX@`
  - `libdir=@CMAKE_INSTALL_FULL_LIBDIR@`
  - `includedir=@CMAKE_INSTALL_FULL_INCLUDEDIR@/Fcitx5/Module`
- Package identity:
  - `Name: Fcitx5Module`
  - `Description: Fcitx Public Module Library`
  - `Version: @FCITX_VERSION@`
- Dependency:
  - `Requires: Fcitx5Core`
- Exported compile flags:
  - `Cflags: -I${includedir}`

### Dependencies
- Requires `Fcitx5Core` to be discoverable in pkg-config environment.
- Relies on CMake-substituted install paths and version tokens.

### Integration role
Provides non-CMake consumers a stable way to obtain include flags and transitive core dependency via pkg-config.

### Risks
- No `Libs:` field: appropriate only if this package is header/config oriented; consumers needing link flags must rely on component-specific pc/cmake configs.
- Absolute include path embedding (`CMAKE_INSTALL_FULL_INCLUDEDIR`) can reduce relocatability.

### Study notes
- Compare with component-level `.pc` files (if any) to understand full link story for module consumers.
- Validate whether `Fcitx Public Module Library` corresponds to actual ABI artifact or just development headers/interfaces.

---

## FILE: `sources/input/fcitx5/src/modules/Fcitx5ModuleConfig.cmake.in`

### Purpose
CMake package config template that enforces component-based discovery for `Fcitx5Module`.

### Important symbols / configuration
- `include(CMakeFindDependencyMacro)` + `find_dependency(Fcitx5Core @FCITX_VERSION@)`:
  - hard dependency on matching Fcitx5Core version.
- Component requirement:
  - If `Fcitx5Module_FIND_COMPONENTS` is empty, marks package not found with explicit message.
- Propagation of caller semantics:
  - `_Fcitx5Module_FIND_PARTS_REQUIRED` mirrors `Fcitx5Module_FIND_REQUIRED`.
  - `_Fcitx5Module_FIND_PARTS_QUIET` mirrors `Fcitx5Module_FIND_QUIETLY`.
- Component loop:
  - `find_package(Fcitx5Module${module} ... PATHS "${FCITX_INSTALL_PREFIX}")`
  - Accumulates `_Fcitx5Module_NOTFOUND_MESSAGE` for required missing components.
- Final failure handling:
  - Sets `Fcitx5Module_NOT_FOUND_MESSAGE` and `Fcitx5Module_FOUND False` if any required component is unresolved.

### Dependencies
- CMake package resolution for:
  - `Fcitx5Core`
  - Per-component packages named `Fcitx5Module<component>`
- `FCITX_INSTALL_PREFIX` variable influences search path.

### Integration role
Acts as umbrella dispatcher: users call `find_package(Fcitx5Module COMPONENTS X Y)`, then this config delegates to component configs and standardizes failure behavior/messages.

### Risks
- Hard failure when no components are requested may surprise consumers expecting umbrella discovery.
- `PATHS "${FCITX_INSTALL_PREFIX}"` can bias search and potentially conflict with standard CMake package resolution if prefix is stale/misconfigured.
- Error message references `CMAKE_CURRENT_LIST_DIR` path regardless of actual searched locations, which may complicate debugging.

### Study notes
- Check how each component installs `Fcitx5Module<component>.cmake` and exported targets.
- Verify where `FCITX_INSTALL_PREFIX` is defined for downstream builds (toolchain/package environments).

