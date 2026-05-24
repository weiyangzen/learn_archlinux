# Research: sources/desktop/kwin/cmake/modules/FindLibeis-1.0.cmake

Source group: `group-010916-776e9952fa3d`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/desktop/kwin/cmake/modules/FindLibdrm.cmake`
- **Purpose:** Custom `find_package` module for `libdrm` on non-Windows, exposing classic variables and imported target `Libdrm::Libdrm`.
- **Important symbols/config:** `Libdrm_FOUND`, `Libdrm_VERSION`, `Libdrm_LIBRARY`, `Libdrm_INCLUDE_DIR`, `Libdrm_DEFINITIONS`, compatibility vars (`Libdrm_LIBRARIES`, `Libdrm_INCLUDE_DIRS`, `Libdrm_VERSION_STRING`), and `FeatureSummary` metadata.
- **Dependencies:** `PkgConfig` (`pkg_check_modules(PKG_Libdrm libdrm)`), `FindPackageHandleStandardArgs`, `FeatureSummary`.
- **Integration role:** Supplies link/include/compile flags for KWin DRM paths while supporting both modern target usage and legacy variable usage.
- **Risks:** `INTERFACE_INCLUDE_DIRECTORIES` is set twice in one `set_target_properties` call, so the first value may be overwritten; this can drop `${Libdrm_INCLUDE_DIR}` from target consumers.
- **Study notes:** CMake minimum checks (`2.8.12`) are legacy compatibility logic; if modernizing, verify downstream still relies on old compatibility vars.

### `sources/desktop/kwin/cmake/modules/FindLibeis-1.0.cmake`
- **Purpose:** Finds `libeis-1.0` and exports imported target `Libeis::Libeis`.
- **Important symbols/config:** `PKG_Libeis_*`, `Libeis_INCLUDE_DIR`, `Libeis_LIBRARY`, `Libeis_VERSION`, and `FOUND_VAR Libeis-1.0_FOUND`.
- **Dependencies:** `PkgConfig`, `FindPackageHandleStandardArgs`.
- **Integration role:** Enables optional EI-related functionality by wiring include paths, library path, and pkg-config cflags into a CMake target.
- **Risks:** Package/FOUND variable naming with `-` and `.` (`Libeis-1.0_FOUND`) is unusual and can be fragile in CMake condition handling and downstream variable expectations.
- **Study notes:** Uses `PATHS` for `find_library` but `HINTS` for include lookup; behavior is fine but inconsistent style vs other modules.

### `sources/desktop/kwin/cmake/modules/FindXKB.cmake`
- **Purpose:** Locates `xkbcommon` and creates `XKB::XKB` imported target.
- **Important symbols/config:** `XKB_FOUND`, `XKB_LIBRARY`, `XKB_INCLUDE_DIR`, `XKB_DEFINITIONS`, `XKB_VERSION`, plus compatibility vars (`XKB_LIBRARIES`, `XKB_INCLUDE_DIRS`).
- **Dependencies:** `PkgConfig` (`xkbcommon`), `FindPackageHandleStandardArgs`, `FeatureSummary`.
- **Integration role:** Core keyboard/input dependency resolution for KWin and consumers expecting either target-based or variable-based linkage.
- **Risks:** Same legacy CMake-version guard pattern as other find modules; may be unnecessary in modern toolchains but still harmless.
- **Study notes:** Windows path intentionally hard-fails to `XKB_FOUND FALSE`; consistent with Unix-only expectation.

### `sources/desktop/kwin/cmake/modules/FindXwayland.cmake`
- **Purpose:** Finds the `Xwayland` executable and reads capability/version metadata from pkg-config.
- **Important symbols/config:** `Xwayland_EXECUTABLE`, `Xwayland_VERSION`, `Xwayland_HAVE_LISTENFD`, `Xwayland_HAVE_ENABLE_EI_PORTAL`, `Xwayland_FOUND`.
- **Dependencies:** `PkgConfig` (`xwayland`), `find_program(Xwayland)`, `find_package_handle_standard_args`.
- **Integration role:** Build-time feature gating for Xwayland runtime options (listenfd / EI portal) and executable presence.
- **Risks:** Module calls `find_package_handle_standard_args` without explicitly `include(FindPackageHandleStandardArgs)`; success depends on prior include state/caller environment.
- **Study notes:** This module validates binary presence, not linkable libs; it is runtime-tool detection rather than library integration.

### `sources/desktop/kwin/cmake/modules/Findgbm.cmake`
- **Purpose:** Finds Mesa `gbm` library and defines imported target `gbm::gbm`.
- **Important symbols/config:** `gbm_FOUND`, `gbm_VERSION`, `gbm_LIBRARY`, `gbm_INCLUDE_DIR`, `gbm_DEFINITIONS`, compatibility vars (`gbm_LIBRARIES`, `gbm_INCLUDE_DIRS`, `gbm_VERSION_STRING`).
- **Dependencies:** `PkgConfig` (`gbm`), `FindPackageHandleStandardArgs`, `FeatureSummary`.
- **Integration role:** Provides EGL/DRM buffer management dependency plumbing for graphics/backend code.
- **Risks:** Lowercase package/target naming is intentional but can be easy to mismatch with case-sensitive `find_package(gbm)` calls in external code.
- **Study notes:** Structure mirrors `FindLibdrm.cmake`; useful for consistency review or shared refactor.

### `sources/desktop/kwin/cmake/modules/Findhwdata.cmake`
- **Purpose:** Locates `hwdata/pnp.ids` data file and exposes directory/file variables.
- **Important symbols/config:** `hwdata_DIR`, `hwdata_PNPIDS_FILE`, `hwdata_FOUND`.
- **Dependencies:** `find_path`, `find_file`, `FindPackageHandleStandardArgs`; Unix-only (`UNIX AND NOT APPLE`).
- **Integration role:** Enables hardware vendor ID name mapping (via `pnp.ids`) for features that need readable hardware identification.
- **Risks:** Search paths are narrow (`/usr/share` + `XDG_DATA_DIRS` hints); non-standard installations may be missed.
- **Study notes:** This is data-file discovery, not library detection; expectations for cross-platform behavior should stay limited.

### `sources/desktop/kwin/cmake/modules/Findlcms2.cmake`
- **Purpose:** Finds `lcms2` and defines imported target `lcms2::lcms2`.
- **Important symbols/config:** `lcms2_FOUND`, `lcms2_VERSION`, `lcms2_LIBRARY`, `lcms2_INCLUDE_DIR`, `lcms2_DEFINITIONS`, plus explicit `INTERFACE_COMPILE_DEFINITIONS CMS_NO_REGISTER_KEYWORD=1`.
- **Dependencies:** `PkgConfig` (`lcms2`), `FindPackageHandleStandardArgs`.
- **Integration role:** Provides color-management dependency wiring and a C++17 compatibility define to avoid `register` keyword issues from upstream headers.
- **Risks:** Injecting `CMS_NO_REGISTER_KEYWORD=1` globally through the imported target affects all consumers; validate that all dependent code expects this behavior.
- **Study notes:** This module includes a concrete upstream-compat workaround, making it more policy-bearing than the other mostly-passive find modules.

