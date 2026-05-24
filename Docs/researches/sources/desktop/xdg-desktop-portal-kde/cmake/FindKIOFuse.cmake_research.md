# Research: sources/desktop/xdg-desktop-portal-kde/cmake/FindKIOFuse.cmake

Source group: `group-017677-d44160d648f9`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/desktop/xdg-desktop-portal-kde/cmake/FindKIOFuse.cmake`

### Purpose
CMake find-module that determines whether `org.kde.KIOFuse` is available as an activatable D-Bus service in the current session bus, and exposes the result via standard `find_package` semantics.

### Important symbols / configuration
- `execute_process(...)`  
  Runs:
  - `dbus-send --session --print-reply --dest=org.freedesktop.DBus ... ListActivatableNames`
  - Captures output into `_kiofuseOut`.
- `set(${CMAKE_FIND_PACKAGE_NAME}_FOUND FALSE)`  
  Initializes package discovery result pessimistically.
- `if("${_kiofuseOut}" MATCHES "\"org.kde.KIOFuse\"")`  
  Regex/string match on raw `dbus-send` output to flip `*_FOUND` to `TRUE`.
- `find_package_handle_standard_args(...)`  
  Standardizes success/failure handling for `find_package`, with explicit failure reason:
  `Could not find DBus service org.kde.KIOFuse...`.

### Dependencies
- Runtime tool dependency: `dbus-send` must exist in build environment.
- Requires access to a **session D-Bus** (`--session`) during CMake configure time.
- Uses CMake module `FindPackageHandleStandardArgs`.

### Integration role
This module is likely consumed by `find_package(KIOFuse ...)` in the project’s CMake flow. Instead of finding headers/libs, it validates service availability on D-Bus, gating KDE portal features that rely on KIOFuse service activation.

### Risks / caveats
- **Environment sensitivity at configure time**: headless CI/minimal chroot may lack session bus or `dbus-send`, causing false negatives.
- **Host-state coupling**: result depends on current machine/session activatable services, not just installed dev files.
- **String-match fragility**: parsing command output via regex could break if output format changes.
- No explicit error handling of `execute_process` exit status; failure path is inferred only from missing match.

### Study notes
- This is a nontraditional `Find*.cmake` pattern: service discovery via D-Bus rather than filesystem artifacts.
- `CMAKE_FIND_PACKAGE_NAME` makes the module reusable under its package invocation name.
- Good candidate for testing under different build contexts (desktop session vs CI container) to verify robustness.

