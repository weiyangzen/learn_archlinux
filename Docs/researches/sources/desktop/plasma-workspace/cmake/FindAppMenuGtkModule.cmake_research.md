# Research: sources/desktop/plasma-workspace/cmake/FindAppMenuGtkModule.cmake

Source group: `group-012487-fa1802a066f3`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/desktop/plasma-workspace/cmake/FindAppMenuGtkModule.cmake`

**Purpose**
- Custom CMake find-module to detect both GTK appmenu loader modules (`gtk-2.0` and `gtk-3.0`) and expose a single package result.

**Important symbols / configuration**
- `find_library(AppMenuGtk2Module_LIBRARY libappmenu-gtk-module.so PATH_SUFFIXES gtk-2.0/modules)`
- `find_library(AppMenuGtk3Module_LIBRARY libappmenu-gtk-module.so PATH_SUFFIXES gtk-3.0/modules)`
- `AppMenuGtkModule_FOUND` is produced via `find_package_handle_standard_args(...)` and requires both library vars.
- `mark_as_advanced(...)` hides raw cache entries in normal CMake GUIs.
- `set_package_properties(...)` adds metadata (`URL`, `DESCRIPTION`) for feature summaries.

**Dependencies**
- CMake modules: `FindPackageHandleStandardArgs`, `FeatureSummary`.
- Runtime artifacts searched: `libappmenu-gtk-module.so` in GTK module subdirs.

**Integration role**
- Acts as a build-time capability gate: downstream logic can `find_package(AppMenuGtkModule)` and only enable GTK appmenu integration when both module variants are present.

**Risks / caveats**
- Hardcoded SONAME (`.so`) and exact filename may be distro/version sensitive.
- Requires both GTK2 and GTK3 modules; environments with only GTK3 will be treated as not found.
- Search relies on default CMake library paths plus suffixes; unusual install layouts may fail detection.

**Study notes**
- This is the “canonical” robust style among the three files: standardized `_FOUND` handling and package metadata.
- Useful reference for writing other Find modules with strict multi-artifact requirements.

---

### `sources/desktop/plasma-workspace/cmake/FindKIOExtras.cmake`

**Purpose**
- Minimal probe module to detect presence of KIO Extras plugin content by locating `thumbnail.so`.

**Important symbols / configuration**
- `find_path(KIOExtras_PATH thumbnail.so PATHS ${KDE_INSTALL_FULL_PLUGINDIR}/kf6/kio/)`
- If found, sets `KIOExtras_FOUND TRUE`.

**Dependencies**
- Relies on `KDE_INSTALL_FULL_PLUGINDIR` being defined by the KDE/ECM install configuration.
- Looks for plugin file `thumbnail.so`.

**Integration role**
- Lightweight feature toggle for optional functionality depending on KIO Extras availability in installed plugin dirs.

**Risks / caveats**
- Detection is heuristic: presence of one file implies package availability.
- Uses fixed plugin filename and `.so` extension; may be brittle across platform/toolchain differences.
- Does not use `find_package_handle_standard_args`, so diagnostics and consistency are limited.

**Study notes**
- Pattern is intentionally simple but less standardized than full CMake find-modules.
- Good candidate for future hardening if cross-platform behavior is needed.

---

### `sources/desktop/plasma-workspace/cmake/FindKIOFuse.cmake`

**Purpose**
- Minimal probe module to detect `kio-fuse` executable in KDE libexec locations.

**Important symbols / configuration**
- `find_program(KIOFuse_PATH kio-fuse PATHS ${KDE_INSTALL_FULL_LIBEXECDIR})`
- If found, sets `KIOFuse_FOUND TRUE`.

**Dependencies**
- Depends on `KDE_INSTALL_FULL_LIBEXECDIR`.
- Depends on executable name `kio-fuse` being installed there.

**Integration role**
- Build-time switch for features that require KIO FUSE runtime helper availability.

**Risks / caveats**
- Strict path hint may miss valid installs outside `KDE_INSTALL_FULL_LIBEXECDIR`.
- No standardized package-handle function; limited error reporting / cache behavior.
- Name/path assumptions can break in custom packaging setups.

**Study notes**
- Similar minimalist style to `FindKIOExtras.cmake`: fast and practical, but less expressive and less portable than richer find logic.


