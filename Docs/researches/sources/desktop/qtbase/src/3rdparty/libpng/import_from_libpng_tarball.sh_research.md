# Research: sources/desktop/qtbase/src/3rdparty/libpng/import_from_libpng_tarball.sh

Source group: `group-014003-1469d231aae9`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/desktop/qtbase/src/3rdparty/libpng/ANNOUNCE`
- **Purpose:** Release bulletin for bundled libpng version and delta from previous release.
- **Important symbols/config:** Version `1.6.58` (dated April 15, 2026); key API mention `png_get_PLTE`.
- **Dependencies:** Points maintainers/users to source package variants and mailing list process.
- **Integration role:** Serves as upgrade provenance for Qt’s vendored copy; explains why a bump may be required.
- **Risks:** Notes a regression in `1.6.56` affecting stale palette data after in-place gamma/background transforms; if Qt ships older snapshot, image correctness bugs may persist.
- **Study notes:** Track this file during future vendored updates to map behavioral fixes to affected call paths (`png_get_PLTE` + transform pipeline).

## FILE: `sources/desktop/qtbase/src/3rdparty/libpng/CMakeLists.txt`
- **Purpose:** Qt-side build definition for bundled static libpng target `BundledLibpng`.
- **Important symbols/config:**  
  - `qt_internal_add_3rdparty_library(BundledLibpng ... STATIC ...)`  
  - Explicit source list (`png*.c` core read/write/transform units).  
  - Defines disable hw opts: `PNG_ARM_NEON_OPT=0`, `PNG_POWERPC_VSX_OPT=0`.  
  - ABI/export tweaks: `PNG_IMPEXP=`, `_CRT_SECURE_NO_DEPRECATE`.  
  - Header module exports: `png.h`, `pngconf.h`, `pnglibconf.h`.
- **Dependencies:**  
  - Always depends on zlib, via `WrapZLIB::WrapZLIB` when `QT_FEATURE_system_zlib` is on.  
  - If not using system zlib, includes `../zlib/src` and links `Qt::Core`.
- **Integration role:** Central bridge between upstream libpng source layout and Qt’s third-party build abstraction/features.
- **Risks:**  
  - Forced disabling of some SIMD backends can reduce performance versus upstream defaults.  
  - Conditional zlib wiring means mis-set `QT_FEATURE_system_zlib` can cause include/link mismatches.
- **Study notes:** Compare with upstream CMake defaults when diagnosing performance or arch-specific behavior differences in Qt builds.

## FILE: `sources/desktop/qtbase/src/3rdparty/libpng/INSTALL`
- **Purpose:** Canonical build/configuration/install guidance across autotools, makefiles, and CMake.
- **Important symbols/config:**  
  - Build flows: `./configure`, `make check`, `cmake .`.  
  - zlib env knobs: `ZLIBLIB`, `ZLIBINC`, `CPPFLAGS`, `LDFLAGS`, `LD_LIBRARY_PATH`.  
  - Feature toggles: `PNG_NO_*`, `PNG_NO_SETJMP`, `PNG_*_SUPPORTED`, `PNG_*_OPT`.  
  - Hardware options and disable flags for ARM/MIPS/SSE/VSX/RVV.
- **Dependencies:** Strong dependency on zlib headers/libs; optional awk tooling for generating `pnglibconf.h` in custom configs.
- **Integration role:** Reference for maintaining the vendored library and reproducing non-default builds/debugging link failures.
- **Risks:**  
  - Custom feature stripping can break ABI/expected APIs (especially for shared libs).  
  - `setjmp/longjmp` caveats include threading concerns; disabling setjmp conflicts with simplified API unless corresponding simplified features are disabled.
- **Study notes:** Key sections for Qt maintainers are hardware optimization control, symbol prefixing, setjmp policy, and common link-order failures (`-lpng` before `-lz`).

## FILE: `sources/desktop/qtbase/src/3rdparty/libpng/LICENSE`
- **Purpose:** Governs redistribution/modification terms and warranty disclaimers for libpng.
- **Important symbols/config:** Dual historical license text: “PNG Reference Library License version 2” plus legacy “version 1” terms for older ranges.
- **Dependencies:** Compliance dependency for any downstream distribution of Qt containing this vendored code.
- **Integration role:** Legal basis for bundling libpng in Qt third-party tree.
- **Risks:**  
  - Must preserve copyright/license notices in source/altered distributions.  
  - Altered versions must be marked; provenance misrepresentation is prohibited.
- **Study notes:** Keep this aligned with actual imported upstream version metadata and any SPDX manifests in repo.

## FILE: `sources/desktop/qtbase/src/3rdparty/libpng/README`
- **Purpose:** High-level orientation for libpng usage, ecosystem pointers, compatibility history, and file inventory.
- **Important symbols/config:**  
  - States version `1.6.58`.  
  - Recommends using chunk accessor APIs (`png_set_<chunk>`, `png_get_<chunk>`) instead of direct struct access.  
  - Notes direct struct access removed from public API since `1.5.0`.
- **Dependencies:** Requires zlib (recommended `>=1.0.4`), references PNG spec docs and mailing lists.
- **Integration role:** Quick map of modules, optimized arch directories, tests, and docs used by Qt vendoring decisions.
- **Risks:**  
  - Historical binary/API compatibility caveats matter when mixing headers/libs across versions.  
  - Older zlib versions may produce invalid compression streams.
- **Study notes:** Useful for mapping source files to functional areas when tracing Qt image pipeline issues (read path vs write path vs transforms).

## FILE: `sources/desktop/qtbase/src/3rdparty/libpng/REUSE.toml`
- **Purpose:** REUSE/SPDX metadata annotation for licensing across the subtree.
- **Important symbols/config:**  
  - `version = 1`; global annotation path `["**"]` with `precedence = "closest"`.  
  - `SPDX-License-Identifier = "Libpng AND libpng-2.0"`.  
  - Enumerates many contributor copyright lines.
- **Dependencies:** Consumed by license-compliance tooling (REUSE/SPDX scanners).
- **Integration role:** Machine-readable legal metadata for Qt compliance workflows.
- **Risks:**  
  - Copyright years here (up to 2024) can drift from files showing 2026 updates, creating compliance inconsistency signals.
- **Study notes:** Validate alignment between this metadata and current imported upstream license/copyright headers after each libpng refresh.

## FILE: `sources/desktop/qtbase/src/3rdparty/libpng/import_from_libpng_tarball.sh`
- **Purpose:** Helper script to refresh Qt’s vendored libpng subset from an unpacked upstream tarball.
- **Important symbols/config:**  
  - Usage: `script libpng_tarball_dir/ $QTDIR/src/3rdparty/libpng/`.  
  - Validates arg count and directory permissions; exits with codes `1/2/3` on failure paths.  
  - `copy_file()` handles optional source->dest rename; explicitly maps `scripts/pnglibconf.h.prebuilt` to `pnglibconf.h`.  
  - `FILES` list defines exactly which docs/headers/sources are imported.
- **Dependencies:** Requires POSIX shell utilities (`mkdir`, `cp`, `dirname`) and upstream directory layout consistency.
- **Integration role:** Controls reproducible vendor sync scope; limits imported artifacts to what Qt intends to ship/build.
- **Risks:**  
  - Static file list can miss newly required upstream files during version bumps.  
  - No checksum/signature verification; trusts local tarball extraction source.
- **Study notes:** When upgrading libpng, diff upstream file set against `FILES` to catch newly introduced platform code/config artifacts.

