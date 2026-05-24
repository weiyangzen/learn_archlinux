# Research: sources/desktop/qtbase/cmake/3rdparty/extra-cmake-modules/find-modules/ECMFindModuleHelpersStub.cmake

Source group: `group-013350-f48b1a9ac650`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/desktop/qtbase/cmake/3rdparty/extra-cmake-modules/find-modules/ECMFindModuleHelpersStub.cmake`

- **Purpose**: Thin compatibility shim that forwards to `../modules/ECMFindModuleHelpers.cmake`.
- **Important symbols/config**: Single `include(...)` using `CMAKE_CURRENT_LIST_DIR`; no variables/functions defined locally.
- **Dependencies**: Requires the ECM helper module to exist at the relative path.
- **Integration role**: Lets find-modules include a stable local filename while centralizing helper logic in one module file.
- **Risks**: Breaks immediately if directory layout changes or helper file is missing.
- **Study notes**: Real behavior lives in `ECMFindModuleHelpers.cmake`; this file is only an indirection point.

## `sources/desktop/qtbase/cmake/3rdparty/extra-cmake-modules/find-modules/FindEGL.cmake`

- **Purpose**: Detect EGL headers/libs, validate compile usability, expose imported target `EGL::EGL`.
- **Important symbols/config**:
  - `ecm_find_package_version_check(EGL)`
  - `pkg_check_modules(PKG_EGL egl)` for hints/flags
  - `EGL_INCLUDE_DIR`, `EGL_LIBRARY`, `EGL_DEFINITIONS`
  - Header-parsed `EGL_VERSION` from `EGL_VERSION_x_y` macros in `egl.h`
  - Compile probe `check_cxx_source_compiles(... HAVE_EGL)`
  - Special case: `EMSCRIPTEN` uses `INTERFACE IMPORTED` target with implicit linkage.
- **Dependencies**:
  - ECM helper stub/functions
  - `PkgConfig`, `FindPackageHandleStandardArgs`, `FeatureSummary`
  - `CheckCXXSourceCompiles`, `CMakePushCheckState`
  - Optional `PlatformGraphics` package hook.
- **Integration role**: Provides consistent EGL discovery and modern target usage for downstream Qt/ECM consumers across native and Emscripten builds.
- **Risks**:
  - Version derived from headers may differ from runtime implementation.
  - Compile test can fail due to toolchain quirks even if files exist.
  - `EGL_DEFINITIONS` may be incomplete if pkg-config metadata is partial.
- **Study notes**: Notably avoids pkg-config version on purpose (Mesa version mismatch concern); includes backward-compatible variables (`EGL_LIBRARIES`, etc.).

## `sources/desktop/qtbase/cmake/3rdparty/extra-cmake-modules/find-modules/FindGLIB2.cmake`

- **Purpose**: Locate GLib2 core plus related libs (`gthread`, optional `gobject`, `gio`) and define imported targets.
- **Important symbols/config**:
  - `pkg_check_modules` for `glib-2.0`, `gthread-2.0`, `gobject-2.0`, `gio-2.0`
  - `GLIB2_INCLUDE_DIRS`, `GLIB2_LIBRARIES`, `GTHREAD2_LIBRARIES`
  - Optional internal include `GLIB2_INTERNAL_INCLUDE_DIR` for `glibconfig.h`
  - Component-ish booleans: `GLIB2_GOBJECT_FOUND`, `GLIB2_GIO_FOUND`
  - Imported targets: `GLIB2::GLIB2`, `GLIB2::GOBJECT`, `GLIB2::GIO`
  - Deprecated aliases (`GLIB2_INCLUDE_DIR`, `GLIB2_LIBRARY`, etc.).
- **Dependencies**:
  - `PkgConfig`, `FindPackageHandleStandardArgs`, `FeatureSummary`
  - Filesystem layout assumptions for `glib-2.0/include/glibconfig.h`.
- **Integration role**: Supplies include/link settings and target abstractions used by consumers that need GLib stack pieces.
- **Risks**:
  - `glibconfig.h` location heuristic may fail on nonstandard packaging.
  - `GOBJECT`/`GIO` discovery is optional and not strongly tied to requested components.
  - Target link interfaces are minimal (e.g., transitive dependencies may be under-specified).
- **Study notes**: This module predates stricter component handling style used in other ECM find modules.

## `sources/desktop/qtbase/cmake/3rdparty/extra-cmake-modules/find-modules/FindWayland.cmake`

- **Purpose**: Component-based discovery for Wayland libraries (`Client`, `Server`, `Cursor`, `Egl`) with imported targets.
- **Important symbols/config**:
  - `Wayland_known_components` and generated per-component defaults:
    - `Wayland_<Comp>_pkg_config`, `_lib`, `_header`, `_component_deps`
  - Explicit dependency: `Wayland_Egl_component_deps Client`
  - `ecm_find_package_parse_components(...)`
  - `ecm_find_package_handle_library_components(...)`
  - Fallback version extraction from `wayland-version.h` if pkg-config version missing.
- **Dependencies**:
  - ECM helper functions (component parsing/handling)
  - `FindPackageHandleStandardArgs`, `FeatureSummary`
  - pkg-config indirectly through helper behavior.
- **Integration role**: Central Wayland linkage abstraction, enabling consumers to request only needed protocol-side libraries.
- **Risks**:
  - Version extraction regex depends on expected macro formatting.
  - Version from `wayland-egl.pc` intentionally unreliable; logic assumes client pkg is found first.
  - Behavior depends heavily on helper-module implementation not shown here.
- **Study notes**: Good example of ECM’s reusable component model; most heavy lifting is delegated to helper macros.

## `sources/desktop/qtbase/cmake/3rdparty/extra-cmake-modules/find-modules/FindWaylandScanner.cmake`

- **Purpose**: Find `wayland-scanner` executable and provide helper functions to generate protocol C/header files from XML.
- **Important symbols/config**:
  - `find_program(WaylandScanner_EXECUTABLE wayland-scanner)`
  - Imported executable target `Wayland::Scanner`
  - Functions:
    - `ecm_add_wayland_client_protocol(out_var PROTOCOL ... BASENAME ...)`
    - `ecm_add_wayland_server_protocol(out_var PROTOCOL ... BASENAME ...)`
  - Generated outputs in `CMAKE_CURRENT_BINARY_DIR`:
    - client header, common code, server header
  - Uses `add_custom_command`, marks outputs `GENERATED`, disables `AUTOMOC` on protocol headers.
- **Dependencies**:
  - ECM version-check helper
  - `FindPackageHandleStandardArgs`, `FeatureSummary`
  - Build-time availability of `wayland-scanner`.
- **Integration role**: Bridges protocol XML specs into build-generated C artifacts consumed by Wayland client/server code.
- **Risks**:
  - No explicit validation for missing `PROTOCOL`/`BASENAME` beyond parse of unknown args.
  - Output filename collisions possible if same basename reused in one binary dir.
  - Build reproducibility depends on external scanner behavior/version.
- **Study notes**: Server helper composes client helper first, so server mode always generates client artifacts too.

## `sources/desktop/qtbase/cmake/3rdparty/extra-cmake-modules/find-modules/FindX11_XCB.cmake`

- **Purpose**: Find `libX11-xcb` compatibility library and expose `X11::XCB`.
- **Important symbols/config**:
  - `pkg_check_modules(PKG_X11_XCB x11-xcb)` for hints/version/flags
  - `X11_XCB_INCLUDE_DIR`, `X11_XCB_LIBRARY`, `X11_XCB_DEFINITIONS`, `X11_XCB_VERSION`
  - `find_package_handle_standard_args(...)`
  - Compatibility aliases: `X11_XCB_LIBRARIES`, `X11_XCB_INCLUDE_DIRS`, `X11_XCB_VERSION_STRING`.
- **Dependencies**:
  - ECM helper version check
  - `PkgConfig`, `FindPackageHandleStandardArgs`, `FeatureSummary`.
- **Integration role**: Supports projects mixing Xlib and XCB interfaces via a dedicated adapter library target.
- **Risks**:
  - Hard dependency on both header and library; no compile probe, so ABI/runtime issues are not detected at configure time.
  - pkg-config hints can be incomplete on custom toolchains.
- **Study notes**: Straightforward single-library find-module pattern with imported target and legacy vars.

## `sources/desktop/qtbase/cmake/3rdparty/extra-cmake-modules/find-modules/FindXCB.cmake`

- **Purpose**: Large component-based finder for core XCB and many extension/util libraries.
- **Important symbols/config**:
  - Ordered `XCB_known_components` list (dependency-sensitive ordering).
  - Default per-component derivation in loop:
    - `XCB_<Comp>_component_deps`, `_pkg_config`, `_lib`, `_header`
    - Optional static override via `USE_XCB_<Comp>_STATIC`.
  - Numerous exceptions overriding defaults (e.g., `XCB_XCB_pkg_config "xcb"`, util headers/libs, composite deps).
  - `ecm_find_package_parse_components(...)` and `ecm_find_package_handle_library_components(...)`.
  - Final `find_package_handle_standard_args(XCB ... HANDLE_COMPONENTS)`.
- **Dependencies**:
  - ECM helper macros provide core component resolution behavior.
  - `FindPackageHandleStandardArgs`, `FeatureSummary`.
- **Integration role**: Canonical entry point for selecting and wiring XCB extension subsets in consumers.
- **Risks**:
  - Module correctness depends on accurate dependency/exception tables; omissions can cause subtle link failures.
  - Mentions `XCB_default_components` but definition is not present in this snippet (may be helper-provided or unset fallback).
  - Static override naming (`lib...a`) assumes specific archive naming conventions.
- **Study notes**: Most logic is metadata-driven; auditing component maps is key when debugging missing headers/libs or wrong link order.

