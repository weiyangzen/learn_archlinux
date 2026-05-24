# Research: sources/desktop/qtbase/src/tools/bootstrap/CMakeLists.txt

Source group: `group-014717-92819699caca`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/desktop/qtbase/src/tools/bootstrap/CMakeLists.txt`

### Purpose
Builds Qt’s `Bootstrap` static library, a minimal-but-capable Core subset used by build-time tools/bootstrapping steps, with explicit source selection and platform-conditional wiring rather than full module defaults.

### Important symbols and configuration
- Target creation and identity:
  - `qt_add_library(Bootstrap STATIC)`
  - `qt_internal_add_sbom(... QT_MODULE NO_INSTALL)` marks SBOM metadata and prevents installation.
- Core compile model:
  - Manually enumerated `corelib` sources (global/io/kernel/serialization/text/time/tools) plus optional bundled PCRE2 sources.
  - `NO_UNITY_BUILD` globally; extra `NO_UNITY_BUILD_SOURCES`/`NO_PCH_SOURCES` for `qcore_mac.mm`.
- Key defines:
  - Internal: `HAVE_CONFIG_H`, `QT_TYPESAFE_FLAGS`
  - Public version macros: `QT_VERSION_MAJOR/MINOR/PATCH/STR`
  - Bootstrap behavior: `QT_BOOTSTRAPPED`, `QT_USE_QSTRINGBUILDER`, `QT_NO_FOREACH`, `QT_NO_CAST_FROM_ASCII`, `QT_NO_CAST_TO_ASCII`
- Include/link surface:
  - Public includes inherited from `Core` target plus `corelib/global`.
  - Base public lib dependency: `Qt::Platform`.
  - Private link: `PlatformCommonInternal`.

### Dependencies
- Platform sources/libraries:
  - UNIX, WIN32, APPLE, MACOS, UIKIT condition blocks add OS-specific filesystem/core code and frameworks/system libs.
  - Windows links `advapi32`, `netapi32`, `ole32`, `shell32`, `user32`; MinGW adds `uuid`.
  - Apple adds Foundation/CoreServices/UIKit as applicable; ObjC++ compile tweaks include `-fobjc-weak`.
- Regex backend:
  - If cross-compiling or no system PCRE2 feature, vendors large PCRE2 source set with `PCRE2_CODE_UNIT_WIDTH=16`, `PCRE2_DISABLE_JIT`; on Win also `PCRE2_STATIC`.
  - Otherwise links `WrapPCRE2::WrapPCRE2`.
- Toolchain condition:
  - `MSVC AND CLANG` links `clang_rt.builtins-*` runtime by architecture.

### Integration role
Acts as foundational utility/runtime library for Qt tools during bootstrap, before full Qt module graph is available. It centralizes a constrained Core implementation and platform shims so tool binaries can compile/link consistently across hosts and cross-build setups.

### Risks / maintenance concerns
- Manual source list can drift from `QtCore` behavior, causing subtle bootstrap/runtime mismatches.
- Heavy conditional matrix (`UNIX/WIN32/APPLE/MACOS/UIKIT`, cross-compile, PCRE2 mode) raises configuration fragility.
- Bundled PCRE2 with JIT disabled may diverge in performance/behavior from system builds.
- Special-case ObjC++/PCH/unity exclusions indicate known compiler/build edge cases that may regress on toolchain updates.
- Direct system-lib/framework linking and compiler-runtime selection are sensitive to SDK/toolchain naming changes.

### Study notes
- This file is primarily a build-graph contract, not feature logic; track it alongside:
  - `qtbase/src/corelib/...` files listed here
  - platform helper targets (`Qt::Platform`, `PlatformCommonInternal`)
  - feature toggles (`QT_FEATURE_system_pcre2`, cross-compiling flags)
- For debugging bootstrap build issues, first verify which condition blocks fired and whether PCRE2 path was vendored or wrapped.

