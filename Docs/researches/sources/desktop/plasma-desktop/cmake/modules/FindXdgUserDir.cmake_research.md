# Research: sources/desktop/plasma-desktop/cmake/modules/FindXdgUserDir.cmake

Source group: `group-011767-09acbba901f2`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/desktop/plasma-desktop/cmake/modules/FindXdgUserDir.cmake`

### Purpose
Provides a minimal CMake find-module for locating the `xdg-user-dir` executable and exposing a standard `*_FOUND` result for downstream build logic.

### Important symbols / configuration
- `find_program(XdgUserDir_EXEC xdg-user-dir)`
  - Searches `PATH` for the binary and stores full path in `XdgUserDir_EXEC`.
- `include(FindPackageHandleStandardArgs)`
  - Pulls in CMake helper macros for consistent package discovery behavior.
- `find_package_handle_standard_args(XdgUserDir ...)`
  - Declares:
    - `FOUND_VAR`: `XdgUserDir_FOUND`
    - `REQUIRED_VARS`: `XdgUserDir_EXEC`
  - Marks package as found only if the executable was located.

### Dependencies
- CMake built-ins: `find_program`, `include`.
- CMake module: `FindPackageHandleStandardArgs`.
- External runtime/tooling dependency: `xdg-user-dir` command (typically from `xdg-user-dirs` package).

### Integration role
Intended for use by `find_package(XdgUserDir)` in higher-level `CMakeLists.txt` or other modules, enabling conditional features or scripts that require querying XDG user directories at build/configure time.

### Risks / limitations
- Binary-only check: validates executable presence, not version/capability.
- Depends on environment `PATH`; nonstandard install prefixes may fail without hint variables.
- No imported target or extra metadata variables are provided, so consumers must use raw `XdgUserDir_EXEC`.

### Study notes
- This is a canonical lightweight find-module pattern.
- If future requirements grow, likely extensions are:
  - version probing (`xdg-user-dir --version` if available),
  - cache/hint variables for custom search paths,
  - clearer consumer-facing variables/docs.

