# Research: sources/desktop/powerdevil/cmake/FindDDCUtil.cmake

Source group: `group-013216-6fc7044810bf`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/desktop/powerdevil/cmake/FindDDCUtil.cmake`

### Purpose
Custom CMake find-module for `ddcutil`/`libddcutil` so the build can detect DDC/CI support and expose include/lib variables to the rest of the project.

### Important symbols and configuration
- `find_package(PkgConfig)` + `pkg_check_modules(PC_LIBDDCUTIL QUIET ddcutil)`
  - Pulls pkg-config metadata when available.
- `LIBDDCUTIL_DEFINITIONS`
  - Set from `PC_LIBDDCUTIL_CFLAGS_OTHER` (extra compile flags).
- `find_path(LIBDDCUTIL_INCLUDE_DIR ddcutil_c_api.h ...)`
  - Locates headers.
- `find_library(LIBDDCUTIL_LIBRARY NAMES libddcutil.so ...)`
  - Locates shared library file.
- `find_package_handle_standard_args(DDCUtil ... LIBDDCUTIL_LIBRARY LIBDDCUTIL_INCLUDE_DIR)`
  - Declares package found only if both lib and include dir exist.
- Output compatibility variables:
  - `LIBDDCUTIL_LIBRARIES`
  - `LIBDDCUTIL_INCLUDE_DIRS`

### Dependencies
- CMake modules: `PkgConfig`, `FindPackageHandleStandardArgs`.
- System components: `pkg-config` metadata for `ddcutil`, header `ddcutil_c_api.h`, shared object `libddcutil.so`.

### Integration role
Acts as a bridge between system-installed `ddcutil` and project build logic; downstream CMake files can gate optional features and link/include using exported variables.

### Risks / caveats
- `find_library(... NAMES libddcutil.so)` is Linux/SONAME-specific; less portable than using `NAMES ddcutil`.
- Defines `LIBDDCUTIL_DEFINITIONS` but does not export it in a namespaced/modern target form.
- Variable naming mixes `DDCUTIL_*` in comments with `LIBDDCUTIL_*` in code, which can confuse consumers.

### Study notes
- This is a legacy-variable-style find module (not imported target based).
- Good candidate for modernization to provide an imported target (e.g., `DDCUtil::DDCUtil`) and better cross-platform library name handling.

---

## `sources/desktop/powerdevil/cmake/FindLibcap.cmake`

### Purpose
Finds Linux capabilities tooling needed by the build/install flow: the `setcap` executable and `libcap` library, and exposes an imported executable target for capability-setting steps.

### Important symbols and configuration
- `find_program(SETCAP_EXECUTABLE NAMES setcap ...)`
  - Resolves path to `setcap`.
- `find_library(Libcap_LIBRARIES NAMES cap ...)`
  - Resolves capability library.
- `find_package_handle_standard_args(Libcap ... REQUIRED_VARS SETCAP_EXECUTABLE Libcap_LIBRARIES)`
  - Package is found only if both program and library exist.
- Imported target:
  - `Libcap::SetCapabilities` (`add_executable(... IMPORTED)`)
  - `IMPORTED_LOCATION` set to `SETCAP_EXECUTABLE`.
- Feature metadata via `set_package_properties(...)` for summary output.

### Dependencies
- CMake module: `FindPackageHandleStandardArgs`, `FeatureSummary`.
- System dependencies: `setcap` binary and `libcap` (`cap`) library.

### Integration role
Centralizes capability prerequisites so higher-level CMake logic can:
- Check `Libcap_FOUND`.
- Link with `Libcap_LIBRARIES`.
- Invoke `Libcap::SetCapabilities` in custom commands/installation hooks to assign file capabilities.

### Risks / caveats
- Linux-specific by design; unavailable on non-Linux platforms.
- Requires both library and tool even if some build paths might only need one.
- Exposes only executable imported target; no imported library target for `libcap`.

### Study notes
- Strong practical pattern: imported executable target avoids hardcoding `setcap` paths in downstream CMake.
- If modernizing, consider adding an imported library target and splitting “tool required” vs “library required” cases where appropriate.

