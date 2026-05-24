# Research: sources/desktop/qtbase/mkspecs/features/mac/no_warn_empty_obj_files.prf

Source group: `group-013794-a437473237e6`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/desktop/qtbase/mkspecs/features/mac/asset_catalogs.prf`
- **Purpose:** Adds Apple asset catalog (`.xcassets`) build/install support to qmake projects, with separate paths for Xcode generator vs non-Xcode builds.
- **Important symbols/config:**
  - `QMAKE_ASSET_CATALOGS` enables feature input catalogs.
  - `QMAKE_ASSET_CATALOGS_BUILD_PATH` output directory; auto-derived from app bundle resources when possible.
  - `QMAKE_ASSET_CATALOGS_APP_ICON` / `QMAKE_ASSET_CATALOGS_LAUNCH_IMAGE` map to actool/Xcode settings.
  - `QMAKE_ASSET_CATALOGS_INSTALL_PATH` controls install destination for produced files.
- **Dependencies:** `resolve_target` feature, `QMAKE_ACTOOL`, `/usr/libexec/PlistBuddy`, shell utilities (`sed`, `mkdir`), platform vars like `platform_identifier`/`deployment_target`.
- **Integration role:** Hooks into `QMAKE_BUNDLE_DATA` on `macx-xcode`; on non-Xcode creates `QMAKE_EXTRA_TARGETS` build step (`asset_catalog_compiler`) and populates `INSTALLS`.
- **Risks:** Runtime `system(...)` invocation of actool during qmake generation can be brittle/slow; hard failure if build path missing; assumes Apple tool availability and parseable plist output.
- **Study notes:** Includes backward-compat warning path for legacy `.xcassets` in `QMAKE_BUNDLE_DATA` and auto-infers `AppIcon` only in that compatibility branch.

## `sources/desktop/qtbase/mkspecs/features/mac/default_post.prf`
- **Purpose:** Main post-configuration policy for Apple targets after generic defaults: SDK checks, arch handling, flags/sysroot, Xcode settings, bundle metadata, and helper targets.
- **Important symbols/config:**
  - Recomputes `QMAKE_MAC_SDK_VERSION` via `xcodeSDKInfo(SDKVersion)` and warns against unsupported SDK ranges (`QT_MAC_SDK_VERSION_MIN/MAX`).
  - Enables `objective_c` unless `no_objective_c`.
  - Default rpaths (`@executable_path/...`, optionally `@loader_path/...`) unless `no_default_rpath`.
  - Arch control via `QMAKE_APPLE_DEVICE_ARCHS`, `QMAKE_APPLE_SIMULATOR_ARCHS`, `only_active_arch`, `single_arch`.
  - Builds Xcode settings (`QMAKE_MAC_XCODE_SETTINGS`) incl. version fields and `PRODUCT_BUNDLE_IDENTIFIER`.
- **Dependencies:** `default_post`, `sdk.prf`’s `xcodeSDKInfo`, Apple platform vars (`device`, `simulator`, deployment vars), Makefile variable export mechanism, `sdk.mk`.
- **Integration role:** Central bridge from qmake config to actual compiler/linker invocation flags and Xcode project attributes; also adds `xcodeproj` target for non-Xcode generators.
- **Risks:** Complex branching across `macx-xcode` vs makefile backends and simulator/device multiplexing; mis-set arch/deployment vars can produce invalid flag matrices; warnings can be silenced (`sdk_no_version_check`) reducing safety.
- **Study notes:** Contains careful multi-arch `-Xarch` path for combined iOS simulator+device builds and PCH per-arch handling, which are key for understanding Apple multi-target builds in qmake.

## `sources/desktop/qtbase/mkspecs/features/mac/default_pre.prf`
- **Purpose:** Early Apple setup before generic defaults: discover/validate Xcode toolchain, Xcode version, default bundle prefix, and baseline Xcode settings.
- **Important symbols/config:**
  - Prepends `CONFIG = asset_catalogs rez ...` to auto-enable those features.
  - Resolves `QMAKE_XCODE_DEVELOPER_PATH` via `xcode-select`, errors if absent/invalid.
  - Resolves `QMAKE_XCODEBUILD_PATH` and checks Xcode license acceptance.
  - Sets `QMAKE_XCODE_VERSION` from `xcodebuild -version`.
  - Initializes `QMAKE_ASSET_CATALOGS_APP_ICON = AppIcon`.
- **Dependencies:** `default_pre`, Apple CLI tools (`xcode-select`, `xcrun`, `xcodebuild`, `PlistBuddy`), optional qmake cache (`cache(...)`).
- **Integration role:** Provides prerequisites required by later `sdk.prf`/`default_post.prf` logic; avoids proceeding with partially configured Xcode environment.
- **Risks:** Hard errors on license/path issues can block CI machines; preference-file lookup for bundle prefix depends on user-local plist availability.
- **Study notes:** Static Qt + Xcode debug-info optimization (`dwarf` only) is intentional for build-time reduction.

## `sources/desktop/qtbase/mkspecs/features/mac/mac.prf`
- **Purpose:** Embeds `Info.plist` into binaries via linker section when producing non-bundle outputs.
- **Important symbols/config:** `QMAKE_INFO_PLIST`; template checks (`app`, `lib`, `plugin`, bundle variants); linker flag `-Wl,-sectcreate,__TEXT,__info_plist,...`.
- **Dependencies:** Correct path normalization with `_PRO_FILE_PWD_`/`OUT_PWD`; Apple linker section support.
- **Integration role:** Ensures metadata inclusion for artifact types where bundle packaging is not used.
- **Risks:** Incorrect plist path resolution yields link-time failure; behavior intentionally skipped for bundle targets, so expectations must match packaging type.
- **Study notes:** Logic is narrowly scoped and conditional, reducing side effects on normal app/lib bundles.

## `sources/desktop/qtbase/mkspecs/features/mac/no_warn_empty_obj_files.prf`
- **Purpose:** Suppresses archive warnings for object files with no symbols, common in Qt’s conditional-compilation patterns.
- **Important symbols/config:** Appends `-no_warning_for_no_symbols` to `QMAKE_RANLIB`; appends `-S` to `QMAKE_AR` to prevent implicit ranlib execution.
- **Dependencies:** Apple/binutils-compatible `ar`/`ranlib` semantics.
- **Integration role:** Keeps build logs cleaner and avoids noisy false-positive warnings in static archive creation.
- **Risks:** Could mask unexpected “empty object” cases that might otherwise indicate real misconfiguration.
- **Study notes:** Pairing `ar -S` with explicit ranlib flags is deliberate to centralize warning control.

## `sources/desktop/qtbase/mkspecs/features/mac/objective_c.prf`
- **Purpose:** Normalizes Objective-C/Objective-C++ source and flags handling into standard qmake source/flag flows.
- **Important symbols/config:**
  - Moves `OBJECTIVE_SOURCES` into `SOURCES`.
  - Removes `QMAKE_CFLAGS`/`QMAKE_CXXFLAGS` from `QMAKE_OBJECTIVE_CFLAGS` to avoid duplication.
  - Merges objective-c flags back into `QMAKE_CFLAGS` and `QMAKE_CXXFLAGS`.
- **Dependencies:** Presence of `OBJECTIVE_SOURCES`/`QMAKE_OBJECTIVE_CFLAGS` from upstream configs.
- **Integration role:** Simplifies compiler invocation model so mixed-language units are handled by normal source lists.
- **Risks:** Flag canonicalization may surprise projects relying on separated Objective-C flag channels.
- **Study notes:** Final `unset(...)` calls show intent to consume and normalize, not preserve parallel variables.

## `sources/desktop/qtbase/mkspecs/features/mac/rez.prf`
- **Purpose:** Defines a custom qmake extra compiler for Apple Rez resource files.
- **Important symbols/config:**
  - Defaults: `QMAKE_REZ=/Developer/Tools/Rez`, `REZ_DIR=.`, `QMAKE_EXT_REZ=.rsrc`.
  - Compiler block `rez_source` with `commands`, `output`, `input=REZ_FILES`, `dependency_type=TYPE_C`.
- **Dependencies:** Rez tool availability at configured path; qmake extra-compiler machinery (`QMAKE_EXTRA_COMPILERS`).
- **Integration role:** Adds resource compilation pipeline separate from normal C/C++ compilation.
- **Risks:** Default Rez path may be outdated on modern Xcode setups; missing tool causes build failures.
- **Study notes:** `no_link` config indicates outputs are build artifacts/resources, not direct link inputs by this rule.

## `sources/desktop/qtbase/mkspecs/features/mac/sdk.mk`
- **Purpose:** Make-time guard that detects SDK version drift between qmake configuration time and build time.
- **Important symbols/config:**
  - Compares `CURRENT_MAC_SDK_VERSION` from `xcrun --sdk ... -show-sdk-version` against exported `QMAKE_MAC_SDK_VERSION`.
  - Skips strict failure if target already up to date (`make --question` check).
  - Emits contextual diagnostics and hard `$(error ^)` requiring clean rebuild.
- **Dependencies:** GNU make shell execution, exported qmake vars (`EXPORT_QMAKE_*`, `EXPORT__QMAKE_STASH_`), xcrun.
- **Integration role:** Included from `default_post.prf` to prevent stale/incompatible incremental builds after Xcode/SDK changes.
- **Risks:** Environment/tooling message parsing is string-based; may produce generic “unknown error” branch; intentional build stop can surprise users after toolchain updates.
- **Study notes:** `QT_MAC_SDK_NO_VERSION_CHECK` is the explicit escape hatch.

## `sources/desktop/qtbase/mkspecs/features/mac/sdk.prf`
- **Purpose:** Resolves SDK metadata/tools via `xcrun`, caches results, and rewrites tool paths/sysroot-sensitive include/tool vars for selected Apple SDK.
- **Important symbols/config:**
  - Requires short SDK name in `QMAKE_MAC_SDK` (e.g., `macosx`, `iphoneos`).
  - `defineReplace(xcodeSDKInfo)` provides cached `Path`, `PlatformPath`, `SDKVersion`.
  - Sets `QMAKE_MAC_SDK_PATH`, `QMAKE_MAC_SDK_PLATFORM_PATH`, `QMAKE_MAC_SDK_VERSION`.
  - Rebinds tool commands (`QMAKE_CC`, `QMAKE_CXX`, `QMAKE_LINK`, `QMAKE_ACTOOL`, etc.) through `xcrun -sdk ... -find`.
- **Dependencies:** `xcrun`, qmake cache/stash, prior `QMAKE_XCODEBUILD_PATH` detection for some error-handling conditions.
- **Integration role:** Foundational SDK abstraction used throughout Apple feature files, especially deployment/sysroot logic in `default_post.prf`.
- **Risks:** Hard errors if SDK info cannot be resolved; cached tool paths may become stale across environment moves without clean cache handling.
- **Study notes:** OpenGL include “sysrootification” mutates `QMAKE_INCDIR_OPENGL` and preserves original in `QMAKE_EXPORT_INCDIR_OPENGL`.

## `sources/desktop/qtbase/mkspecs/features/mac/toolchain.prf`
- **Purpose:** Ensures `sdk.prf` runs before generic toolchain logic so SDK-adjusted compiler paths are in place first.
- **Important symbols/config:** Conditional `sdk: load(sdk)` then `load(toolchain)`.
- **Dependencies:** `sdk` config flag and base `toolchain` feature.
- **Integration role:** Ordering shim; prevents default toolchain resolution from capturing pre-SDK tool executables.
- **Risks:** If `CONFIG += sdk` is omitted, SDK-specific normalization is skipped by design.
- **Study notes:** Small file but high leverage due to load-order control.

