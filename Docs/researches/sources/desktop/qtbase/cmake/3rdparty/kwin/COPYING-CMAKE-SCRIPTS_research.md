# Research: sources/desktop/qtbase/cmake/3rdparty/kwin/COPYING-CMAKE-SCRIPTS

Source group: `group-013352-321459501369`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/desktop/qtbase/cmake/3rdparty/kwin/COPYING-CMAKE-SCRIPTS`

- **Purpose**: BSD-3-Clause-style license text governing reuse of the bundled KWin CMake scripts.
- **Important symbols/configuration**: Three redistribution conditions (retain notice in source/binary, no author-name endorsement), plus full warranty/liability disclaimer.
- **Dependencies**: None (legal metadata only).
- **Integration role**: Referenced by attribution metadata (`qt_attribution.json`) as the canonical license file for this 3rd-party bundle.
- **Risks**: Packaging/compliance risk if notices are dropped in redistributed binaries or docs.
- **Study notes**: Treat as compliance artifact; not executable build logic.

## FILE: `sources/desktop/qtbase/cmake/3rdparty/kwin/FindLibdrm.cmake`

- **Purpose**: Custom CMake finder for `libdrm`, exposing both legacy vars and modern imported target `Libdrm::Libdrm`.
- **Important symbols/configuration**:
  - Version guards: hard fail if `CMAKE_VERSION < 2.8.12`, warning if project minimum < 2.8.12.
  - Platform logic: disabled on Windows; VXWORKS override (`gfxLibDRM`, sysroot lib path).
  - Output vars: `Libdrm_FOUND`, `Libdrm_VERSION`, `Libdrm_LIBRARIES`, `Libdrm_INCLUDE_DIRS`, `Libdrm_DEFINITIONS`.
  - Imported target properties: `IMPORTED_LOCATION`, `INTERFACE_COMPILE_OPTIONS`, `INTERFACE_INCLUDE_DIRECTORIES`.
  - Extra include-directory append loop for `libdrm` / `drm` suffixes.
- **Dependencies**: `PkgConfig`, `FindPackageHandleStandardArgs`, `FeatureSummary`; system pkg `libdrm` (or VXWORKS variant).
- **Integration role**: Build-time detection layer for DRM userspace API; normalizes linking/include flags for downstream Qt/KWin-related build targets.
- **Risks**:
  - Very old CMake compatibility code increases maintenance surface.
  - Include-dir suffix auto-append may introduce redundant/nonexistent include paths on some layouts.
  - Windows always sets `Libdrm_FOUND FALSE`; consumers must gate features correctly.
- **Study notes**: Pattern source for other finders here (pkg-config + imported target + compatibility vars).

## FILE: `sources/desktop/qtbase/cmake/3rdparty/kwin/FindLibinput.cmake`

- **Purpose**: Finder for `libinput` with imported target `Libinput::Libinput`.
- **Important symbols/configuration**:
  - Same CMake 2.8.12 guard pattern.
  - `pkg_check_modules(PKG_Libinput QUIET libinput)`.
  - Searches header `libinput.h`, library name `input`.
  - Exposes `Libinput_*` vars and compatibility aliases (`Libinput_LIBRARIES`, etc.).
- **Dependencies**: `PkgConfig`, `FindPackageHandleStandardArgs`, `FeatureSummary`; system `libinput`.
- **Integration role**: Enables optional input-stack integration in Unix-like builds via normalized target/flags.
- **Risks**:
  - Library lookup by `input` name can be fragile across distro naming/linker setups.
  - Windows hard-disabled; missing guards in callers could cause feature misconfiguration.
- **Study notes**: Simpler than `FindLibdrm`/`Findgbm` (no VXWORKS branch, no include-suffix loop).

## FILE: `sources/desktop/qtbase/cmake/3rdparty/kwin/FindXKB.cmake`

- **Purpose**: Finder for `xkbcommon`, exposing target `XKB::XKB`.
- **Important symbols/configuration**:
  - Same CMake version gate.
  - `pkg_check_modules(PKG_XKB QUIET xkbcommon)`.
  - Header probe `xkbcommon/xkbcommon.h`; library probe `xkbcommon`.
  - Sets `XKB_DEFINITIONS`, `XKB_LIBRARIES`, `XKB_INCLUDE_DIRS`, `XKB_VERSION`, `XKB_FOUND`.
- **Dependencies**: `PkgConfig`, `FindPackageHandleStandardArgs`, `FeatureSummary`; system `xkbcommon`.
- **Integration role**: Build-time keyboard layout/keymap dependency detection for compositor/input paths.
- **Risks**:
  - No `mark_as_advanced`, so cache noise differs from other find modules.
  - Windows forced false path requires robust feature gating upstream.
- **Study notes**: Closely follows KDE-era finder template; easier modernization target to `find_package` config mode if upstream package exports one.

## FILE: `sources/desktop/qtbase/cmake/3rdparty/kwin/Findgbm.cmake`

- **Purpose**: Finder for Mesa GBM, exposing target `gbm::gbm`.
- **Important symbols/configuration**:
  - Same CMake 2.8.12 enforcement/warning.
  - VXWORKS branch maps to `gfxMesaEGL` and sysroot lib directory.
  - `pkg_check_modules(PKG_gbm QUIET gbm "${_vxworks_lib_gbm_library_name}")`.
  - Searches `gbm.h` and library `gbm` (or VXWORKS override).
  - Exposes `gbm_*` vars plus compatibility aliases.
- **Dependencies**: `PkgConfig`, `FindPackageHandleStandardArgs`, `FeatureSummary`; system `gbm`/Mesa.
- **Integration role**: Core graphics buffer-management dependency resolver for Wayland/DRM graphics paths.
- **Risks**:
  - Lowercase package/target naming (`gbm::gbm`) differs from other modules, easy to misuse in mixed conventions.
  - VXWORKS dual-name probing may hide incorrect host-target mixes if sysroot is misconfigured.
- **Study notes**: Functionally parallel to `FindLibdrm`; useful pair for DRM/GBM feature toggles.

## FILE: `sources/desktop/qtbase/cmake/3rdparty/kwin/REUSE.toml`

- **Purpose**: REUSE compliance metadata declaring copyright/license for files in this directory.
- **Important symbols/configuration**:
  - `version = 1`.
  - Annotation path `["**"]` with `precedence = "closest"`.
  - SPDX fields: `SPDX-FileCopyrightText` (3 entries), `SPDX-License-Identifier = "BSD-3-Clause"`.
- **Dependencies**: REUSE/SPDX tooling (external compliance tools), not runtime/build tooling.
- **Integration role**: Machine-readable legal metadata for automated license scanning in source distributions.
- **Risks**: Broad glob can mask per-file exceptions if future files need different licensing and no closer annotation is added.
- **Study notes**: Aligns with `qt_attribution.json` and `COPYING-CMAKE-SCRIPTS`; indicates intentional third-party vendoring hygiene.

## FILE: `sources/desktop/qtbase/cmake/3rdparty/kwin/qt_attribution.json`

- **Purpose**: Qt third-party attribution manifest for this vendored KWin CMake module set.
- **Important symbols/configuration**:
  - Identity/version: `"Id": "kwin"`, `"Version": "5.13.4"`.
  - Usage scope: `"QtUsage": "Used as part of the build system."`, `"QtParts": ["tools"]`.
  - Legal linkage: `"LicenseId": "BSD-3-Clause"`, `"LicenseFile": "COPYING-CMAKE-SCRIPTS"`.
- **Dependencies**: Qt’s attribution/compliance pipeline; references local license file.
- **Integration role**: Connects this directory to Qt’s upstream third-party reporting and legal disclosure flow.
- **Risks**:
  - Staleness risk if bundled scripts diverge from declared upstream version/license metadata.
  - Compliance risk if `LicenseFile` path changes without updating manifest.
- **Study notes**: Serves as authoritative metadata bridge between source files and Qt legal reporting.

