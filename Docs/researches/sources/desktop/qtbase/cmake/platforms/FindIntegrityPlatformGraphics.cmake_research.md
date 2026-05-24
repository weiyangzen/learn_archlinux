# Research: sources/desktop/qtbase/cmake/platforms/FindIntegrityPlatformGraphics.cmake

Source group: `group-013358-60d26a901240`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/desktop/qtbase/cmake/platforms/FindIntegrityPlatformGraphics.cmake`

**Purpose**
- CMake find-module for `IntegrityPlatformGraphics` (INTEGRITY RTOS graphics integration).
- Normalizes discovery into a standard imported target: `IntegrityPlatformGraphics::IntegrityPlatformGraphics`.

**Important symbols / configuration**
- Fallback behavior:
  - If `IntegrityPlatformGraphics_REQUIRED_LIBRARIES` is unset, it is initialized from `_qt_igy_gui_libs` (temporary compatibility path).
- `find_package_handle_standard_args(...)` requires:
  - `IntegrityPlatformGraphics_LIBRARY`
  - `IntegrityPlatformGraphics_INCLUDE_DIR`
  - `IntegrityPlatformGraphics_REQUIRED_LIBRARIES`
- On success, creates imported static target with:
  - `IMPORTED_LOCATION` = library file
  - `INTERFACE_INCLUDE_DIRECTORIES` = include path
  - `target_link_libraries(... INTERFACE ${IntegrityPlatformGraphics_LIBRARIES_PACK})`
- Compatibility variable:
  - `IntegrityPlatformGraphics_LIBRARIES` mirrors `IntegrityPlatformGraphics_LIBRARY`.

**Dependencies**
- CMake module `FindPackageHandleStandardArgs`.
- External/toolchain-provided variables:
  - `IntegrityPlatformGraphics_*` variables and `_qt_igy_gui_libs`.

**Integration role**
- Supplies a target Qt can link against for platform graphics on INTEGRITY.
- Exposes include path and packed link libs for downstream consumers.

**Risks / caveats**
- Uses both singular library (`..._LIBRARY`) and packed libs (`..._LIBRARIES_PACK`); misconfiguration can produce partial linkage.
- Fallback to `_qt_igy_gui_libs` is explicitly temporary; stale toolchain config could hide missing explicit required-libs setup.
- Marks only `IntegrityPlatformGraphics_LIBRARY` advanced; other knobs remain user-visible and potentially inconsistent.

**Study notes**
- Compare how `..._REQUIRED_LIBRARIES` and `..._LIBRARIES_PACK` are expected to differ in Qt toolchain files.
- Track where `_qt_igy_gui_libs` is set to assess migration status of the “temporary fall back”.

---

### `sources/desktop/qtbase/cmake/platforms/FindPlatformGraphics.cmake`

**Purpose**
- Dispatcher/unifier module selecting platform-specific graphics package (`Integrity` or `VxWorks`) and exposing a single portable target: `PlatformGraphics::PlatformGraphics`.

**Important symbols / configuration**
- Platform selection by `CMAKE_SYSTEM_NAME`:
  - `"Integrity"` → `IntegrityPlatformGraphics`
  - `"VxWorks"` → `VxWorksPlatformGraphics`
  - Other OS: sets `PlatformGraphics_FOUND FALSE` and returns.
- Validates both:
  - `${platform}PlatformGraphics_FOUND`
  - existence of target `${platform}PlatformGraphics::${platform}PlatformGraphics`
- Creates interface imported target `PlatformGraphics::PlatformGraphics` linking to platform target.
- Copies platform-provided compile-check requirements (if present):
  - `${platform}PlatformGraphics_REQUIRED_LIBRARIES`
  - `${platform}PlatformGraphics_REQUIRED_INCLUDES`
  - `${platform}PlatformGraphics_REQUIRED_DEFINITIONS`
  into private target properties `_qt_internal_platform_graphics_required_*`.
- Defines helper function:
  - `platform_graphics_extend_check_cxx_source_required_variables()`
  - Appends stored requirements into `CMAKE_REQUIRED_LIBRARIES/INCLUDES/DEFINITIONS` in parent scope.

**Dependencies**
- Relies on platform find-modules (`FindIntegrityPlatformGraphics.cmake`, `FindVxWorksPlatformGraphics.cmake`) and their target/export conventions.
- Intended for use with CMake feature checks using `CMAKE_REQUIRED_*`.

**Integration role**
- Central abstraction layer so higher-level Qt CMake logic can depend on one target and one helper function regardless of underlying RTOS.
- Bridges platform-specific config into compile/link test contexts.

**Risks / caveats**
- Silent hard-return for non-Integrity/VxWorks means no fallback path; callers must handle `PlatformGraphics_FOUND=FALSE`.
- Conditional checks like `if(${platform}PlatformGraphics_REQUIRED_${known_var})` depend on variable existence/content shape.
- Helper mutates global-ish `CMAKE_REQUIRED_*` (parent scope), which can leak into subsequent checks if not carefully managed by callers.

**Study notes**
- Locate call sites of `platform_graphics_extend_check_cxx_source_required_variables()` to verify required-variable lifecycle.
- Confirm both platform modules always define expected REQUIRED_* variables when compile checks are needed.

---

### `sources/desktop/qtbase/cmake/platforms/FindVxWorksPlatformGraphics.cmake`

**Purpose**
- CMake find-module for VxWorks platform graphics.
- Exposes standardized imported target `VxWorksPlatformGraphics::VxWorksPlatformGraphics`.

**Important symbols / configuration**
- `find_package_handle_standard_args(...)` requires:
  - `VxWorksPlatformGraphics_LIBRARIES_PACK`
  - `VxWorksPlatformGraphics_REQUIRED_LIBRARIES`
- On success, creates interface imported target with:
  - `INTERFACE_INCLUDE_DIRECTORIES` = `VxWorksPlatformGraphics_INCLUDE_DIR`
  - `INTERFACE_LINK_LIBRARIES` = `VxWorksPlatformGraphics_LIBRARIES_PACK`
  - `INTERFACE_COMPILE_DEFINITIONS` = `VxWorksPlatformGraphics_DEFINES`
- Also sets:
  - `VxWorksPlatformGraphics_REQUIRED_DEFINITIONS` from `..._DEFINES` for compile checks.

**Dependencies**
- CMake `FindPackageHandleStandardArgs`.
- Toolchain or cache variables for include dirs, packed libs, and defines.

**Integration role**
- Supplies VxWorks-specific graphics link/include/define metadata.
- Feeds required definitions into the generic dispatcher (`FindPlatformGraphics.cmake`) path for feature test setup.

**Risks / caveats**
- `VxWorksPlatformGraphics_INCLUDE_DIR` and `..._DEFINES` are used but not listed in `REQUIRED_VARS`; module can be “found” with incomplete include/define metadata.
- Distinction between `REQUIRED_LIBRARIES` vs `LIBRARIES_PACK` again requires disciplined toolchain variable population.

**Study notes**
- Verify whether Qt intentionally treats includes/defines as optional for VxWorks, or if this is a potential robustness gap.
- Check if toolchain files consistently set `VxWorksPlatformGraphics_REQUIRED_LIBRARIES` separate from packed link list.

