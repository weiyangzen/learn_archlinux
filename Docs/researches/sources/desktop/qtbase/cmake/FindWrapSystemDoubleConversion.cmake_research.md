# Research: sources/desktop/qtbase/cmake/FindWrapSystemDoubleConversion.cmake

Source group: `group-013339-2abbe765d22d`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/desktop/qtbase/cmake/CODESTYLE.md`
- **Purpose:** Unofficial style guide for Qt’s CMake code to reduce formatting/semantics drift.
- **Key symbols/config:** Naming rules (`qt_`, `qt_internal_`, `_qt_`), snake/shouty/pascal case conventions, function-vs-macro guidance, `if()` evaluation patterns.
- **Dependencies/integration:** Policy doc for contributors editing Qt CMake modules; aligns behavior across find modules/helpers.
- **Risks/study notes:** Explicitly “guideline” not enforced formatter; local-file convention can override global rules, so style consistency is partly social.

### `sources/desktop/qtbase/cmake/FindATSPI2.cmake`
- **Purpose:** Locate ATSPI2 via pkg-config.
- **Key symbols/config:** `pkg_check_modules(ATSPI2 IMPORTED_TARGET "atspi-2")`, `ATSPI2_FOUND`, target check `PkgConfig::ATSPI2`.
- **Dependencies/integration:** Depends on `PkgConfig`; exposes standard `find_package(ATSPI2)` behavior for optional accessibility features.
- **Risks/study notes:** Hard-fails to not found if pkg target missing; no manual fallback path/library search.

### `sources/desktop/qtbase/cmake/FindBundletool.cmake`
- **Purpose:** Find Android `bundletool` executable/jar and create imported executable target.
- **Key symbols/config:** `Bundletool_EXECUTABLE`, env override `Bundletool_EXECUTABLE`, target `Bundletool::Bundletool`.
- **Dependencies/integration:** Uses `find_file`, `FindPackageHandleStandardArgs`; consumed by Android packaging/signing flows.
- **Risks/study notes:** Env override force-cache logic is subtle; `find_file` with `bundletool.jar` may resolve jar where caller expects executable semantics.

### `sources/desktop/qtbase/cmake/FindDB2.cmake`
- **Purpose:** Find IBM DB2 client headers/libs and publish imported target.
- **Key symbols/config:** `DB2_ROOT`, `DB2_INCLUDE_DIR`, `DB2_LIBRARY`, target `DB2::DB2`, package metadata.
- **Dependencies/integration:** Uses `find_path/find_library`, `FeatureSummary`; used by Qt SQL plugin configuration.
- **Risks/study notes:** Variable naming alternates singular/plural (`DB2_LIBRARY` vs `DB2_LIBRARIES`) but final target wiring is coherent.

### `sources/desktop/qtbase/cmake/FindDirectFB.cmake`
- **Purpose:** Find DirectFB with pkg-config.
- **Key symbols/config:** `pkg_check_modules(DirectFB IMPORTED_TARGET "directfb")`, `DirectFB_FOUND`.
- **Dependencies/integration:** Pkg-config-only probe for platform/backends that still support DirectFB.
- **Risks/study notes:** No non-pkg-config fallback; legacy backend dependency might often be absent on modern distros.

### `sources/desktop/qtbase/cmake/FindEventfd.cmake`
- **Purpose:** Find QNX `eventfd` library and expose `Eventfd::Eventfd`.
- **Key symbols/config:** `Eventfd_LIBRARY`, `Eventfd_INCLUDE_DIR`, interface imported target.
- **Dependencies/integration:** Used in QNX-specific build paths; idempotent early return if target already exists.
- **Risks/study notes:** Interface target links raw library path; cross-toolchain sysroot mismatches can surface here.

### `sources/desktop/qtbase/cmake/FindGLESv2.cmake`
- **Purpose:** Detect usable OpenGL ES 2 setup, including compile-time API check.
- **Key symbols/config:** `HAVE_GLESv2`, `GLESv2_LIBRARY`, `GLESv2_INCLUDE_DIR`, optional `EGL`, iOS/EMSCRIPTEN special handling, target `GLESv2::GLESv2`.
- **Dependencies/integration:** Uses `CheckCXXSourceCompiles`, `PlatformGraphics`, framework path translation for Apple.
- **Risks/study notes:** Uses `set(CMAKE_REQUIRED_LIBRARY ...)` when restoring (likely typo vs `CMAKE_REQUIRED_LIBRARIES`), worth verifying for side effects in subsequent checks.

### `sources/desktop/qtbase/cmake/FindGLESv3.cmake`
- **Purpose:** Detect OpenGL ES 3 availability via link/include and compile probe.
- **Key symbols/config:** `HAVE_GLESv3`, `GLESv3_LIBRARY`, `GLESv3_INCLUDE_DIR`, target `GLESv3::GLESv3`.
- **Dependencies/integration:** Depends on `EGL` optionally; Apple framework normalization; supports iOS special link flags.
- **Risks/study notes:** Similar mutable `CMAKE_REQUIRED_*` state handling as GLESv2; compile test is API-level capability gate.

### `sources/desktop/qtbase/cmake/FindGSSAPI.cmake`
- **Purpose:** Locate GSSAPI with platform-aware library preference.
- **Key symbols/config:** `GSSAPI_INCLUDE_DIRS`, `GSSAPI_LIBRARIES`, `gssapi_library_names`, target `GSSAPI::GSSAPI`.
- **Dependencies/integration:** pkg-config hinting plus manual `find_library`; special macOS framework-first behavior.
- **Risks/study notes:** macOS logic intentionally avoids `libgssapi_krb5.tbd` symbol gaps; this is a compatibility hotspot.

### `sources/desktop/qtbase/cmake/FindGTK3.cmake`
- **Purpose:** Locate GTK3 with optional minimum version passthrough.
- **Key symbols/config:** `__gtk3_required_version` from `${CMAKE_FIND_PACKAGE_NAME}_FIND_VERSION`, `PkgConfig::GTK3`.
- **Dependencies/integration:** pkg-config-only finder; used for platform theme/plugin integrations.
- **Risks/study notes:** Strictly tied to pkg-config package naming `gtk+-3.0`; no fallback.

### `sources/desktop/qtbase/cmake/FindInterbase.cmake`
- **Purpose:** Find Interbase/Firebird client headers/libs and define imported target.
- **Key symbols/config:** `Interbase_ROOT`, `Interbase_INCLUDE_DIR`, `Interbase_LIBRARY`, target `Interbase::Interbase`.
- **Dependencies/integration:** SQL driver configuration path; includes package metadata.
- **Risks/study notes:** `INTERFACE_INCLUDE_DIRECTORIES` includes trailing `;` in property string; usually harmless but untidy.

### `sources/desktop/qtbase/cmake/FindJeMalloc.cmake`
- **Purpose:** Discover `jemalloc` through pkg-config.
- **Key symbols/config:** `pkg_check_modules(JeMalloc IMPORTED_TARGET "jemalloc")`, `JeMalloc_FOUND`.
- **Dependencies/integration:** Optional allocator feature gate.
- **Risks/study notes:** No manual fallback; availability depends on distro packaging.

### `sources/desktop/qtbase/cmake/FindLibb2.cmake`
- **Purpose:** Find optimized Blake2 library (`libb2`) and create `Libb2::Libb2`.
- **Key symbols/config:** pkg-config branch vs manual `find_path/find_library` branch; early return if target exists.
- **Dependencies/integration:** Crypto/hash dependency wrapper for Qt components needing BLAKE2 routines.
- **Risks/study notes:** In pkg-config branch it sets `Libb2_FOUND` explicitly; in manual branch relies on standard args, so consistency checks should include both paths.

### `sources/desktop/qtbase/cmake/FindLibproxy.cmake`
- **Purpose:** Find `libproxy` with minimum version.
- **Key symbols/config:** `pkg_check_modules(Libproxy IMPORTED_TARGET "libproxy-1.0>=0.4.16")`.
- **Dependencies/integration:** Network proxy auto-detection backend for Qt networking.
- **Risks/study notes:** pkg-config-only; minimum version constraint can fail on conservative distributions.

### `sources/desktop/qtbase/cmake/FindLibsystemd.cmake`
- **Purpose:** Find `libsystemd`.
- **Key symbols/config:** `PkgConfig::Libsystemd`, `Libsystemd_FOUND`.
- **Dependencies/integration:** Optional system integration (journald, service interactions).
- **Risks/study notes:** No fallback lookup.

### `sources/desktop/qtbase/cmake/FindLibudev.cmake`
- **Purpose:** Find `libudev`.
- **Key symbols/config:** `PkgConfig::Libudev`, `Libudev_FOUND`.
- **Dependencies/integration:** Device enumeration/input/hotplug integration paths.
- **Risks/study notes:** pkg-config availability required.

### `sources/desktop/qtbase/cmake/FindLiburing.cmake`
- **Purpose:** Find `liburing`.
- **Key symbols/config:** `PkgConfig::Liburing`, `Liburing_FOUND`.
- **Dependencies/integration:** Optional async I/O backend capability.
- **Risks/study notes:** Kernel/userspace compatibility not validated here; only package presence.

### `sources/desktop/qtbase/cmake/FindMimer.cmake`
- **Purpose:** Locate Mimer SQL client across Windows/macOS/Linux layouts.
- **Key symbols/config:** `MimerSQL_ROOT`, architecture-specific lib hints, target `MimerSQL::MimerSQL`.
- **Dependencies/integration:** SQL driver dependency resolver with many manual fallback paths.
- **Risks/study notes:** pkg-config variable mismatch (`pkg_check_modules(PC_Mimer ...)` but later uses `PC_MimerSQL_*`) looks suspicious and likely reduces pkg-config effectiveness.

### `sources/desktop/qtbase/cmake/FindMtdev.cmake`
- **Purpose:** Find `mtdev`.
- **Key symbols/config:** `PkgConfig::Mtdev`, `Mtdev_FOUND`.
- **Dependencies/integration:** Touch/input stack optional dependency.
- **Risks/study notes:** No non-pkg-config branch.

### `sources/desktop/qtbase/cmake/FindMySQL.cmake`
- **Purpose:** Locate MySQL/MariaDB client libs with pkg-config or root-hint fallback.
- **Key symbols/config:** `MySQL_ROOT`, `MySQL_INCLUDE_DIR`, `MySQL_LIBRARY`, optional `MySQL_LIBRARY_DEBUG`, target `MySQL::MySQL`.
- **Dependencies/integration:** Core SQL plugin dependency path, multi-config aware debug library support.
- **Risks/study notes:** `NO_PACKAGE_ROOT_PATH` use can alter expected search behavior; check cross builds for library path leakage.

### `sources/desktop/qtbase/cmake/FindNodeAddonApi.cmake`
- **Purpose:** Find Node Addon API headers (`napi.h`) and expose no-link include target.
- **Key symbols/config:** `NODE_ADDON_API_ROOT`, env fallback, target `NodeAddonApi::NodeAddonApi`, `_qt_is_nolink_target`.
- **Dependencies/integration:** For Node interop tooling requiring headers only.
- **Risks/study notes:** Header-only detection; runtime Node/N-API compatibility is outside scope.

### `sources/desktop/qtbase/cmake/FindOracle.cmake`
- **Purpose:** Locate Oracle OCI client include/lib.
- **Key symbols/config:** `Oracle_ROOT`, `Oracle_INCLUDE_DIR`, `Oracle_LIBRARY`, target `Oracle::OCI`.
- **Dependencies/integration:** SQL Oracle driver setup.
- **Risks/study notes:** Comment says imported target `Oracle::Oracle`, implementation creates `Oracle::OCI`; callers must follow actual target.

### `sources/desktop/qtbase/cmake/FindPPS.cmake`
- **Purpose:** Find QNX PPS library and expose `PPS::PPS`.
- **Key symbols/config:** `PPS_LIBRARY`, `PPS_INCLUDE_DIR`, interface imported target.
- **Dependencies/integration:** QNX platform facilities.
- **Risks/study notes:** Lightweight finder; assumes standard names/locations.

### `sources/desktop/qtbase/cmake/FindPostgreSQL.cmake`
- **Purpose:** Bundled/compat PostgreSQL finder (for CMake <3.20) with version/component handling.
- **Key symbols/config:** `PostgreSQL_INCLUDE_DIR`, `PostgreSQL_LIBRARY(_RELEASE/_DEBUG)`, `PostgreSQL_TYPE_INCLUDE_DIR`, `PostgreSQL_VERSION_STRING`, target `PostgreSQL::PostgreSQL`.
- **Dependencies/integration:** Falls through to CMake’s upstream module for newer CMake; otherwise provides robust cross-platform search and import behavior.
- **Risks/study notes:** Large legacy compatibility surface; parsing binary/header strings for version is brittle but pragmatic for old setups.

### `sources/desktop/qtbase/cmake/FindRenderDoc.cmake`
- **Purpose:** Locate RenderDoc headers and provide header-only imported target.
- **Key symbols/config:** `RenderDoc_INCLUDE_DIR`, target `RenderDoc::RenderDoc`.
- **Dependencies/integration:** Optional graphics debugging integration.
- **Risks/study notes:** No library/probe checks; include presence is treated as sufficient.

### `sources/desktop/qtbase/cmake/FindSlog2.cmake`
- **Purpose:** Find QNX `slog2` and provide `Slog2::Slog2`.
- **Key symbols/config:** `Slog2_LIBRARY`, `Slog2_INCLUDE_DIR`, interface imported target.
- **Dependencies/integration:** QNX logging integration.
- **Risks/study notes:** Minimal finder; no version checks.

### `sources/desktop/qtbase/cmake/FindTslib.cmake`
- **Purpose:** Find `tslib`.
- **Key symbols/config:** `PkgConfig::Tslib`, `Tslib_FOUND`.
- **Dependencies/integration:** Touchscreen stack backend for embedded Linux.
- **Risks/study notes:** pkg-config-only path.

### `sources/desktop/qtbase/cmake/FindWrapAtomic.cmake`
- **Purpose:** Determine if C++ atomics need explicit `-latomic`; expose wrapper target.
- **Key symbols/config:** compile tests `HAVE_STDATOMIC`, `HAVE_STDATOMIC_WITH_LIB`, target `WrapAtomic::WrapAtomic`.
- **Dependencies/integration:** Build-system portability shim consumed by Qt internals.
- **Risks/study notes:** Good pattern for capability probing; check toolchains where atomics require nonstandard flags.

### `sources/desktop/qtbase/cmake/FindWrapBacktrace.cmake`
- **Purpose:** Wrap `Backtrace` finder into stable Qt target.
- **Key symbols/config:** `find_package(Backtrace)`, target `WrapBacktrace::WrapBacktrace`.
- **Dependencies/integration:** Optional stacktrace/diagnostics support.
- **Risks/study notes:** Assumes `Backtrace_LIBRARY`/`Backtrace_INCLUDE_DIR` semantics from upstream module.

### `sources/desktop/qtbase/cmake/FindWrapBrotli.cmake`
- **Purpose:** Robust multi-source Brotli discovery (vcpkg config, pkg-config, manual).
- **Key symbols/config:** targets `WrapBrotli::WrapBrotli{Dec,Enc,Common}`, `WrapBrotli_FOUND`, config-specific imported locations.
- **Dependencies/integration:** Compression dependency wrapper used by Qt network/web stacks.
- **Risks/study notes:** Complex branching and package-not-found cleanup; important to test all toolchain/package-manager paths.

### `sources/desktop/qtbase/cmake/FindWrapDBus1.cmake`
- **Purpose:** Wrap DBus1 detection with env preservation workaround for pkg-config side effects.
- **Key symbols/config:** caches/restores `PKG_CONFIG_*` env vars; `WrapDBus1_FOUND`; required vars include `DBus1_*`.
- **Dependencies/integration:** Critical for Linux desktop integration; guards duplicate target creation in static top-level builds.
- **Risks/study notes:** Environment mutation is fragile if interrupted; workaround tied to upstream DBus issue behavior.

### `sources/desktop/qtbase/cmake/FindWrapFreetype.cmake`
- **Purpose:** Resolve Freetype via system-or-bundled policy helper.
- **Key symbols/config:** `qt_find_package_system_or_bundled(...)` with wrapper/bundled/system target names.
- **Dependencies/integration:** Delegates behavior to `QtFindWrapHelper`; centralizes selection logic.
- **Risks/study notes:** Real logic is external; must inspect helper for precedence rules.

### `sources/desktop/qtbase/cmake/FindWrapHarfbuzz.cmake`
- **Purpose:** Resolve Harfbuzz via system-or-bundled helper.
- **Key symbols/config:** wrapper target `WrapHarfbuzz::WrapHarfbuzz`, system target `WrapSystemHarfbuzz::...`.
- **Dependencies/integration:** Same helper-driven pattern as other bundled/system dependencies.
- **Risks/study notes:** Behavior depends on global bundled policy and helper implementation.

### `sources/desktop/qtbase/cmake/FindWrapJpeg.cmake`
- **Purpose:** Resolve JPEG dependency via system-or-bundled helper.
- **Key symbols/config:** targets `WrapJpeg::WrapJpeg`, `WrapSystemJpeg::WrapSystemJpeg`, bundled `BundledLibjpeg`.
- **Dependencies/integration:** Common image codec dependency abstraction.
- **Risks/study notes:** Same external-helper dependency as other wrap modules.

### `sources/desktop/qtbase/cmake/FindWrapOpenGL.cmake`
- **Purpose:** Provide stable OpenGL wrapper target with platform-specific handling.
- **Key symbols/config:** `WrapOpenGL_FOUND`, target `WrapOpenGL::WrapOpenGL`, Apple framework path handling, Linux OpenGL-only component fallback.
- **Dependencies/integration:** Normalizes OpenGL linkage behavior across CMake versions/platforms.
- **Risks/study notes:** Apple relocatability workaround is subtle and critical for `.prl` correctness.

### `sources/desktop/qtbase/cmake/FindWrapOpenSSL.cmake`
- **Purpose:** Wrap OpenSSL SSL linkage (plus Windows extra link libs) after header finder.
- **Key symbols/config:** depends on `WrapOpenSSLHeaders`; target `WrapOpenSSL::WrapOpenSSL`; mutates `OpenSSL::Crypto` interface on Windows.
- **Dependencies/integration:** Networking/TLS dependency wrapper.
- **Risks/study notes:** `find_package_handle_standard_args` checks raw OpenSSL vars, not `WrapOpenSSL_FOUND`; verify mismatch cases where headers found but SSL target unavailable.

### `sources/desktop/qtbase/cmake/FindWrapOpenSSLHeaders.cmake`
- **Purpose:** Header-only OpenSSL wrapper with cross-compiling root-path workaround.
- **Key symbols/config:** temporary `CMAKE_FIND_ROOT_PATH` append for `OPENSSL_ROOT_DIR`; target `WrapOpenSSLHeaders::WrapOpenSSLHeaders`; `_qt_is_nolink_target`.
- **Dependencies/integration:** Used by full OpenSSL wrapper and any header-only probes.
- **Risks/study notes:** Correctly restores root path; crucial in Android/sysroot scenarios.

### `sources/desktop/qtbase/cmake/FindWrapPCRE2.cmake`
- **Purpose:** Resolve PCRE2 via system-or-bundled helper.
- **Key symbols/config:** wrapper/system/bundled target triplet.
- **Dependencies/integration:** Regex engine selection abstraction.
- **Risks/study notes:** Actual detection semantics are helper-defined.

### `sources/desktop/qtbase/cmake/FindWrapPNG.cmake`
- **Purpose:** Resolve PNG via system-or-bundled helper.
- **Key symbols/config:** `WrapPNG::WrapPNG` and `WrapSystemPNG::WrapSystemPNG`.
- **Dependencies/integration:** Image codec dependency policy point.
- **Risks/study notes:** Same helper indirection considerations.

### `sources/desktop/qtbase/cmake/FindWrapResolv.cmake`
- **Purpose:** Detect resolver API availability and optional resolver library.
- **Key symbols/config:** `LIBRESOLV`, `HAVE_LIBRESOLV_FUNCTIONS`, target `WrapResolv::WrapResolv`, C++ standard pin to 11 for test.
- **Dependencies/integration:** Networking DNS functionality probe.
- **Risks/study notes:** Compile test checks specific APIs (`res_nmkquery`, `res_nsend`, `dn_expand`); platform libc variants may differ.

### `sources/desktop/qtbase/cmake/FindWrapRt.cmake`
- **Purpose:** Detect whether realtime functions need/allow `librt` and wrap it.
- **Key symbols/config:** tests `HAVE_GETTIME`, `HAVE_SHM_OPEN_SHM_UNLINK`; target `WrapRt::WrapRt`.
- **Dependencies/integration:** Low-level time/shared-memory portability shim.
- **Risks/study notes:** Accepts either test passing; broad but appropriate for varied libc behavior.

### `sources/desktop/qtbase/cmake/FindWrapSystemDoubleConversion.cmake`
- **Purpose:** Find system `double-conversion` via config target or manual search.
- **Key symbols/config:** target `WrapSystemDoubleConversion::WrapSystemDoubleConversion`; vars `DOUBLE_CONVERSION_*`; optional version propagation.
- **Dependencies/integration:** Backend for numeric conversion used by QtCore internals.
- **Risks/study notes:** Supports diverse packaging (CMake config, SCons-built distros, Conan); many code paths worth matrix testing.

### `sources/desktop/qtbase/cmake/FindWrapSystemFreetype.cmake`
- **Purpose:** Find system Freetype config/module and normalize target naming.
- **Key symbols/config:** picks from `Freetype::Freetype` or `freetype`; target `WrapSystemFreetype::WrapSystemFreetype`.
- **Dependencies/integration:** Font rendering system dependency wrapper.
- **Risks/study notes:** Handles vcpkg casing differences; required vars list adapts if `FREETYPE_LIBRARIES` present.

### `sources/desktop/qtbase/cmake/FindWrapSystemHarfbuzz.cmake`
- **Purpose:** Find system Harfbuzz with fallback for broken config files (notably Gentoo).
- **Key symbols/config:** checks `harfbuzz::harfbuzz` include dirs; fallback pkg-config/manual target creation.
- **Dependencies/integration:** Text shaping dependency wrapper for Qt text stack.
- **Risks/study notes:** Adds `/harfbuzz` suffix to include dirs in manual target path transformation; this is a fragile but intentional normalization.

### `sources/desktop/qtbase/cmake/FindWrapSystemJpeg.cmake`
- **Purpose:** Find system JPEG and wrap target.
- **Key symbols/config:** `JPEG::JPEG` to `WrapSystemJpeg::WrapSystemJpeg`.
- **Dependencies/integration:** Core image codec path.
- **Risks/study notes:** Minimal wrapper; depends on upstream `FindJPEG` target correctness.

### `sources/desktop/qtbase/cmake/FindWrapSystemMd4c.cmake`
- **Purpose:** Find system md4c, with compatibility for old non-namespaced target.
- **Key symbols/config:** `md4c::md4c` expected; creates namespaced alias if only `md4c` exists.
- **Dependencies/integration:** Markdown parsing dependency wrapper.
- **Risks/study notes:** Good backward-compat pattern for changing upstream target conventions.

### `sources/desktop/qtbase/cmake/FindWrapSystemPCRE2.cmake`
- **Purpose:** Find system PCRE2 16-bit target or fallback via pkg-config/manual.
- **Key symbols/config:** preferred `PCRE2::16BIT`; fallback `PCRE2_LIBRARIES/PCRE2_INCLUDE_DIRS`; target `WrapSystemPCRE2::WrapSystemPCRE2`.
- **Dependencies/integration:** Regex backend for QtCore.
- **Risks/study notes:** Cleans `PACKAGES_NOT_FOUND` noise when primary `find_package(PCRE2)` fails; helpful for clean diagnostics.

### `sources/desktop/qtbase/cmake/FindWrapSystemPNG.cmake`
- **Purpose:** Wrap system PNG target.
- **Key symbols/config:** `PNG::PNG`, `WrapSystemPNG_VERSION`, target `WrapSystemPNG::WrapSystemPNG`.
- **Dependencies/integration:** System image codec route.
- **Risks/study notes:** Version source can come from `PNG_VERSION` or `PNG_VERSION_STRING`; consistent fallback.

### `sources/desktop/qtbase/cmake/FindWrapSystemSQLite3.cmake`
- **Purpose:** Wrap system SQLite3 target with old-target fallback.
- **Key symbols/config:** prefers `SQLite3::SQLite3`, falls back to deprecated `SQLite::SQLite3`.
- **Dependencies/integration:** SQL/storage dependency path.
- **Risks/study notes:** `find_package_handle_standard_args` requires `SQLite3_LIBRARIES` and `SQLite3_INCLUDE_DIRS`; ensure those vars are exported in all CMake versions used.

### `sources/desktop/qtbase/cmake/FindWrapSystemZLIB.cmake`
- **Purpose:** Wrap system ZLIB with Apple special linkage.
- **Key symbols/config:** `WrapSystemZLIB_FOUND`, target `WrapSystemZLIB::WrapSystemZLIB`, Apple uses `-lz`.
- **Dependencies/integration:** Compression backbone for multiple Qt modules.
- **Risks/study notes:** Apple path avoids absolute framework path relocatability issues and iOS simulator/device switching issues.

### `sources/desktop/qtbase/cmake/FindWrapVulkan.cmake`
- **Purpose:** Wrap Vulkan full library target.
- **Key symbols/config:** `find_package(Vulkan QUIET)`, target `WrapVulkan::WrapVulkan`.
- **Dependencies/integration:** Graphics backend dependency for Vulkan-enabled features.
- **Risks/study notes:** FPHSA checks `Vulkan_LIBRARY`/`Vulkan_INCLUDE_DIR`; may not perfectly reflect target-based-only discoveries.

### `sources/desktop/qtbase/cmake/FindWrapVulkanHeaders.cmake`
- **Purpose:** Header-only Vulkan wrapper, with Apple MoltenVK include propagation.
- **Key symbols/config:** `WrapVulkanHeaders::WrapVulkanHeaders`, `_qt_is_nolink_target`, `_qt_skip_include_dir_for_pri`.
- **Dependencies/integration:** Enables Vulkan header usage without forcing library linkage.
- **Risks/study notes:** Apple include path heuristics are path-layout dependent; robust but heuristic-heavy.

### `sources/desktop/qtbase/cmake/FindWrapZLIB.cmake`
- **Purpose:** Resolve ZLIB via system-or-bundled helper.
- **Key symbols/config:** `WrapZLIB::WrapZLIB`, system target `WrapSystemZLIB::WrapSystemZLIB`.
- **Dependencies/integration:** Policy wrapper around compression backend selection.
- **Risks/study notes:** Delegates behavior to `QtFindWrapHelper`.

### `sources/desktop/qtbase/cmake/FindWrapZSTD.cmake`
- **Purpose:** Find ZSTD via config targets or pkg-config/manual fallback.
- **Key symbols/config:** supports `zstd::libzstd(_shared/_static)` and creates `WrapZSTD::WrapZSTD`.
- **Dependencies/integration:** Compression dependency abstraction for modules using zstd.
- **Risks/study notes:** Multi-config library import setup is detailed; verify debug/release naming on nonstandard toolchains.

### `sources/desktop/qtbase/cmake/FindXKB_COMMON_X11.cmake`
- **Purpose:** Find `xkbcommon-x11` with min version.
- **Key symbols/config:** `pkg_check_modules(XKB_COMMON_X11 ... "xkbcommon-x11>=0.4.1")`.
- **Dependencies/integration:** Keyboard/X11 integration features.
- **Risks/study notes:** pkg-config-only path.

### `sources/desktop/qtbase/cmake/FindXRender.cmake`
- **Purpose:** Find XRender via pkg-config, with pre-existing-target shortcut.
- **Key symbols/config:** checks `PkgConfig::XRender` first, else runs `pkg_check_modules`.
- **Dependencies/integration:** X11 rendering extensions dependency.
- **Risks/study notes:** Slightly unusual branch order but avoids redundant pkg check if target already defined.

### `sources/desktop/qtbase/cmake/ModuleDescription.json.in`
- **Purpose:** Template for module metadata JSON.
- **Key symbols/config:** placeholders `${target}`, `${PROJECT_VERSION}`, `${platforms_information}`.
- **Dependencies/integration:** Consumed during configure/generation for module manifesting.
- **Risks/study notes:** Trailing-comma handling depends on `${extra_module_information}` formatting.

### `sources/desktop/qtbase/cmake/PkgConfigLibrary.pc.in`
- **Purpose:** Template for generated `.pc` pkg-config file.
- **Key symbols/config:** install dirs, `Libs`, `Cflags`, `Requires`; generator expressions used in template content.
- **Dependencies/integration:** Publishes Qt libs for pkg-config-based consumers.
- **Risks/study notes:** Uses CMake generator expressions in a `.pc` template pipeline; correct evaluation timing is crucial.

### `sources/desktop/qtbase/cmake/Qt3rdPartyLibraryConfig.cmake.in`
- **Purpose:** Config package template for Qt-built 3rd-party libraries.
- **Key symbols/config:** includes dependencies, targets precheck, targets/versionless targets, optional extra includes.
- **Dependencies/integration:** Installed with each Qt-managed 3rd-party library for downstream `find_package`.
- **Risks/study notes:** Inclusion ordering and `__qt_*_skip_include_targets_file` guard are key to partial target-selection behavior.

### `sources/desktop/qtbase/cmake/Qt3rdPartyLibraryHelpers.cmake`
- **Purpose:** Core helpers for creating/installing Qt-managed 3rd-party libs/header modules.
- **Key symbols/config:** `qt_internal_add_3rdparty_library`, `qt_internal_add_cmake_library`, `qt_internal_add_3rdparty_header_module`, SBOM/export/install machinery.
- **Dependencies/integration:** Central integration point between build graph, install exports, qmake-compat artifacts, and SBOM.
- **Risks/study notes:** High-complexity orchestrator; `qt_internal_add_3rdparty_header_module` parses with undefined `option_args` (likely empty by intent, but worth audit).

### `sources/desktop/qtbase/cmake/QtAndroidHelpers.cmake`
- **Purpose:** Android-specific target properties, dependency XML generation, javadoc/source-jar tooling.
- **Key symbols/config:** `QT_ANDROID_*` target properties, `qt_internal_android_dependencies`, `qt_internal_add_javadoc_target`, `qt_internal_create_source_jar`.
- **Dependencies/integration:** Bridges Qt module metadata into Android deploy tooling (`androiddeployqt`) and docs packaging.
- **Risks/study notes:** String/path manipulation and XML emission are sensitive to delimiters/spaces; macro `section` and unquoted vars deserve careful regression testing.

### `sources/desktop/qtbase/cmake/QtAndroidSignPackage.cmake`
- **Purpose:** Script-mode signing for `.aab` (jarsigner) and `.apk` (apksigner + zipalign check).
- **Key symbols/config:** required vars `PROGRAM`, `UNSIGNED_PACKAGE`, `SIGNED_PACKAGE`, `ZIPALIGN_PATH`; keystore env vars `QT_ANDROID_KEYSTORE_*`.
- **Dependencies/integration:** Post-build packaging/signing step in Android release workflows.
- **Risks/study notes:** Secrets are read from environment; missing pass vars can fail late; zipalign is checked but its result isn’t explicitly validated before sign call.

### `sources/desktop/qtbase/cmake/QtAppHelpers.cmake`
- **Purpose:** Helper API for defining internal Qt applications and finalizing app metadata/rpaths.
- **Key symbols/config:** `qt_internal_add_app`, delayed target-info properties, SBOM integration, `qt_internal_finalize_app`.
- **Dependencies/integration:** Standardizes app build/install behavior across Qt tools/utilities.
- **Risks/study notes:** Deprecates `PUBLIC_LIBRARIES`; delayed property model means order of property assignment vs finalizer matters.

### `sources/desktop/qtbase/cmake/QtAutoDetect.cmake`
- **Purpose:** Thin entrypoint to auto-detection setup.
- **Key symbols/config:** includes `QtAutoDetectHelpers.cmake`, calls `qt_internal_setup_autodetect()`.
- **Dependencies/integration:** Invoked early to set platform/toolchain defaults.
- **Risks/study notes:** Actual behavior entirely delegated to helpers.

### `sources/desktop/qtbase/cmake/QtAutoDetectHelpers.cmake`
- **Purpose:** Comprehensive pre-project/platform/toolchain auto-detection logic.
- **Key symbols/config:** detectors for wasm/android/ohos/apple/vcpkg/win-arm/linux-x86/pch; policy minimum handling; cross-compilation heuristics.
- **Dependencies/integration:** Critical for initial cache defaults and toolchain-file selection before/around `project()`.
- **Risks/study notes:** Very high coupling to CMake policy/version behavior and vendor SDK layouts; excellent candidate for scenario-based tests per platform.

### `sources/desktop/qtbase/cmake/QtAutogenHelpers.cmake`
- **Purpose:** Unified control over AUTOMOC/UIC/RCC and manual moc command generation.
- **Key symbols/config:** `qt_autogen_tools_initial_setup`, `qt_enable_autogen_tool`, `qt_manual_moc`, `qt_make_output_file`.
- **Dependencies/integration:** Core codegen orchestration for Qt meta-object workflow across targets.
- **Risks/study notes:** Manual moc path is powerful but fragile; target-property/genex expansion and Apple framework handling are complexity points.

### `sources/desktop/qtbase/cmake/QtBaseCMakeTesting.cmake`
- **Purpose:** Optional entry to build CMake build-system tests.
- **Key symbols/config:** option `BUILD_CMAKE_TESTING`, adds `cmake/tests` subdir.
- **Dependencies/integration:** Developer/CI validation of build-system logic.
- **Risks/study notes:** Disabled by default; coverage depends on explicit enablement.

### `sources/desktop/qtbase/cmake/QtBaseConfigureTests.cmake`
- **Purpose:** Run configure-time architecture/linker/platform capability tests and print diagnostics.
- **Key symbols/config:** `qt_run_config_test_architecture`, linker version-script test, WinNT define enforcement, many status print helpers.
- **Dependencies/integration:** Feeds cache vars/features used by downstream Qt configuration and conditional compilation.
- **Risks/study notes:** Uses `try_compile`/binary string extraction; cross/multi-arch edge cases are inherently brittle but heavily instrumented.

### `sources/desktop/qtbase/cmake/QtBaseGlobalTargets.cmake`
- **Purpose:** Creates/exports global Qt CMake packages/targets and installs public/private CMake infrastructure.
- **Key symbols/config:** `GlobalConfig`/`GlobalConfigPrivate`/`Platform*` targets, Qt6Config generation, install/copy strategy for prefix builds, helper/module installation.
- **Dependencies/integration:** Central backbone for downstream `find_package(Qt6 ...)`, internal build internals packaging, toolchain wrappers.
- **Risks/study notes:** Extremely central and side-effect-heavy; relocation logic, file-copy mirroring, and platform-specific branches are key maintenance risk areas.

### `sources/desktop/qtbase/cmake/QtBaseHelpers.cmake`
- **Purpose:** qtbase build orchestration helpers and macros for standalone/full builds.
- **Key symbols/config:** symlink-path guard, auto-detect entry, pre-project setup, install helpers, `qt_internal_qtbase_build_repo`.
- **Dependencies/integration:** Coordinates setup sequence: internals package, tests, global targets, subdirs, installs.
- **Risks/study notes:** Macro-based flow means scope-sensitive behavior; ordering is critical for cache/toolchain correctness.

### `sources/desktop/qtbase/cmake/QtBaseTopLevelHelpers.cmake`
- **Purpose:** Top-level (super-repo) coordination hooks around autodetect, module path, testing, and end-of-config tasks.
- **Key symbols/config:** `qt_internal_top_level_setup_autodetect`, `...after_project`, `...end`, `...after_add_subdirectory`.
- **Dependencies/integration:** Connects qtbase logic to umbrella Qt superbuild/top-level configuration.
- **Risks/study notes:** Relies on `__qt6_qtbase_src_path` being correctly defined; missing path fails hard.

### `sources/desktop/qtbase/cmake/QtBuild.cmake`
- **Purpose:** Minimal entrypoint to initialize build/global variables.
- **Key symbols/config:** calls `qt_internal_setup_build_and_global_variables()`.
- **Dependencies/integration:** Bootstrap include used early in build flow.
- **Risks/study notes:** Thin wrapper; correctness depends fully on included internals.

### `sources/desktop/qtbase/cmake/QtBuildCMakeFromSourcesScript.cmake`
- **Purpose:** CI/helper script to clone, configure, build, and install CMake itself from sources.
- **Key symbols/config:** path prep (`QT_CI_CUSTOM_*` vars), repo URL selection (`QT_COIN_GIT_DAEMON`/`QT_CI_CMAKE_GIT_REMOTE`), Windows MSVC prefix script generation, configure/build/install execute_process chain.
- **Dependencies/integration:** Used for toolchain bootstrapping scenarios where an up-to-date CMake is built as part of CI.
- **Risks/study notes:** `qt_internal_get_cmake_or_env_or_default` checks `if(${var_name_to_check})` instead of dereferencing dynamic var name, which can misread inputs; Windows batch wrapping and env-based behavior should be validated carefully.

