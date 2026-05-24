# Research: sources/desktop/qtbase/mkspecs/features/ctest_testcase_installed.prf

Source group: `group-013790-43a160ff8e97`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/desktop/qtbase/mkspecs/features/benchmark.prf`
- **Purpose:** Enables benchmark test behavior by loading testcase feature logic.
- **Important symbols/config:** `load(testcase)`.
- **Dependencies:** `testcase.prf`.
- **Integration role:** Thin alias feature; benchmark targets are derived from testcase machinery.
- **Risks/study notes:** Behavior is entirely inherited; changes in `testcase.prf` directly affect benchmarks.

## `sources/desktop/qtbase/mkspecs/features/build_pass.prf`
- **Purpose:** Prevents automatic qmake regeneration during build passes.
- **Important symbols/config:** `CONFIG += no_autoqmake`.
- **Dependencies:** None explicit.
- **Integration role:** Stabilizes multi-pass/exclusive builds by avoiding recursive qmake invocations.
- **Risks/study notes:** Can hide stale makefiles if project metadata changes but qmake is not rerun manually.

## `sources/desktop/qtbase/mkspecs/features/ccache.prf`
- **Purpose:** Wraps compiler/linker commands with `ccache` (or configured cache launcher).
- **Important symbols/config:** `launcher_prefix`, `QMAKE_CACHE_LAUNCHER_PREFIX`, `CCACHE_SLOPPINESS`, `CCACHE_CPP2`, `tools` selection.
- **Dependencies:** `sdk.prf` on Darwin; compiler vars like `QMAKE_CC`, `QMAKE_CXX`, `QMAKE_LINK*`.
- **Integration role:** Global command-prefix injection into toolchain commands.
- **Risks/study notes:** Special-cases MSVC due to `sccache` link.exe behavior; PCH handling is sensitive and platform-gated.

## `sources/desktop/qtbase/mkspecs/features/cmake_functions.prf`
- **Purpose:** Utility replace-functions for CMake file generation.
- **Important symbols/config:** `cmakeModuleName`, `cmakeModuleList`, `cmakeTargetPath(s)`, `cmakePortablePaths`, `cmakeProcessLibs`, `cmakeRelativePath`.
- **Dependencies:** Qt module metadata (`QT.<module>.*`), `QT_SYSROOT`.
- **Integration role:** Shared helper layer used by `create_cmake.prf` and CMake test features.
- **Risks/study notes:** Path/sysroot transformations are subtle; incorrect relative/absolute handling can break relocatability.

## `sources/desktop/qtbase/mkspecs/features/cmdline.prf`
- **Purpose:** Configure project as command-line app.
- **Important symbols/config:** `win32: CONFIG *= console`, `macos: CONFIG -= app_bundle`.
- **Dependencies:** Platform scopes.
- **Integration role:** Adjusts executable type and bundle policy.
- **Risks/study notes:** On macOS removes app bundle assumptions for tooling/tests expecting CLI binary layout.

## `sources/desktop/qtbase/mkspecs/features/configure.prf`
- **Purpose:** Implements compile-test framework (`qtCompileTest`) used during configure/probing.
- **Important symbols/config:** `cache()`, `QMAKE_CONFIG_LOG`, `QMAKE_CONFIG_TESTS_DIR`, `qtCompileTest`, `config_<test>`, `done_config_<test>`.
- **Dependencies:** `configure_base.prf`, qmake/make invocation, `qtRunLoggedCommand`.
- **Integration role:** Runs isolated test projects, caches pass/fail, updates `CONFIG`.
- **Risks/study notes:** Cache invalidation requires `CONFIG+=recheck`; test dir cleanup/build commands can fail silently without verbose logging.

## `sources/desktop/qtbase/mkspecs/features/configure_base.prf`
- **Purpose:** Base infrastructure for configure-time command execution and logging.
- **Important symbols/config:** `QMAKE_MAKE` selection, env prefix/suffix, `qtLog`, `qtPersistLog`, `qtPersistedLog`, `qtRunLoggedCommand`.
- **Dependencies:** Host OS, makefile generator type.
- **Integration role:** Normalizes make command and captures command output into config log.
- **Risks/study notes:** Unsupported generators hard-error; `MAKEFLAGS` reset is intentional to avoid fatal inherited flags.

## `sources/desktop/qtbase/mkspecs/features/coverage.prf`
- **Purpose:** Applies coverage instrumentation flags for trace-pc-guard or source-based modes.
- **Important symbols/config:** `coverage_trace_pc_guard`, `coverage_source_based`, `QMAKE_*_COVERAGE_*`.
- **Dependencies:** Compiler/linker flags pre-defined by mkspec.
- **Integration role:** Feature toggle layer for modern sanitizer-style coverage.
- **Risks/study notes:** Requires compatible compiler/runtime; combines with other optimization/link flags carefully.

## `sources/desktop/qtbase/mkspecs/features/create_cmake.prf`
- **Purpose:** Generates Qt5 CMake package/config/import files for modules/plugins.
- **Important symbols/config:** `CMAKE_*` path variables, module/plugin dependency lists, debug/release handling, install targets, template substitutions.
- **Dependencies:** `cmake_functions.prf`, Qt module metadata, templates under `data/cmake`, build config (`debug_and_release`, static/shared, platform).
- **Integration role:** Core bridge from qmake-built Qt modules to downstream CMake consumers.
- **Risks/study notes:** High complexity around platform naming and relocatability (`/usr` move workaround); strict test requirement (`tests/auto/cmake`) can block generation.

## `sources/desktop/qtbase/mkspecs/features/ctest_testcase.prf`
- **Purpose:** Configure CMake-based tests against build-tree Qt.
- **Important symbols/config:** `CMAKE_TEST_LOCATION`, computed `CMAKE_PREFIX_PATH`.
- **Dependencies:** `ctest_testcase_common.prf`, `QMAKE_MKSPECS`.
- **Integration role:** Sets search path to local module prefixes before common CTest logic.
- **Risks/study notes:** Prefix path assembly depends on mkspec list shape; path quoting correctness matters on Windows.

## `sources/desktop/qtbase/mkspecs/features/ctest_testcase_common.prf`
- **Purpose:** Implements `check` target that configures and runs CTest.
- **Important symbols/config:** CMake/CTest version checks, generator selection, module define/version injection, `check.commands`.
- **Dependencies:** `cmake`, `ctest`, `cmake_functions.prf`, `qtHaveModule`, `resolve_depends`.
- **Integration role:** Standardized CMake integration test execution from qmake.
- **Risks/study notes:** Hard minimum CMake `3.1.0`; missing tools degrade to skipped tests, not hard failure.

## `sources/desktop/qtbase/mkspecs/features/ctest_testcase_installed.prf`
- **Purpose:** Runs CMake tests against installed-prefix Qt in prefix builds.
- **Important symbols/config:** `prefix_build` scope, `CMAKE_PREFIX_PATH = $$[QT_INSTALL_PREFIX]`, `CONFIG += insignificant_test`.
- **Dependencies:** `ctest_testcase_common.prf`.
- **Integration role:** Installed-layout validation with non-fatal test semantics.
- **Risks/study notes:** Only active under `prefix_build`; failures may be masked by insignificant behavior.

## `sources/desktop/qtbase/mkspecs/features/dbusadaptors.prf`
- **Purpose:** Configures D-Bus adaptor code generation mode.
- **Important symbols/config:** `dbus_type = adaptor`, `qdbusxml2cpp_option = -a`.
- **Dependencies:** `dbuscommon.pri`.
- **Integration role:** Mode wrapper for shared D-Bus generation pipeline.
- **Risks/study notes:** Real logic lives in common file.

## `sources/desktop/qtbase/mkspecs/features/dbuscommon.pri`
- **Purpose:** Shared D-Bus XML-to-C++ generation (headers, sources, moc) for adaptor/interface modes.
- **Important symbols/config:** `qdbusOutputBasename`, dynamic groups, `QMAKE_EXTRA_COMPILERS` entries for header/source/moc.
- **Dependencies:** `moc.prf`, `qtPrepareTool(QMAKE_QDBUSXML2CPP)`, XML filename conventions.
- **Integration role:** Automates D-Bus stub generation with per-group custom flags.
- **Risks/study notes:** Input validation only checks filename pattern; malformed XML caught later by tool execution.

## `sources/desktop/qtbase/mkspecs/features/dbusinterfaces.prf`
- **Purpose:** Configures D-Bus interface generation mode.
- **Important symbols/config:** `dbus_type = interface`, `qdbusxml2cpp_option = -p`.
- **Dependencies:** `dbuscommon.pri`.
- **Integration role:** Interface-mode wrapper.
- **Risks/study notes:** Same pipeline risks as `dbuscommon.pri`.

## `sources/desktop/qtbase/mkspecs/features/declarative_debug.prf`
- **Purpose:** Enables declarative debugging define.
- **Important symbols/config:** `DEFINES += QT_DECLARATIVE_DEBUG`.
- **Dependencies:** None.
- **Integration role:** Compile-time switch for QML/declarative debug paths.
- **Risks/study notes:** May expose debug behavior in production if enabled unintentionally.

## `sources/desktop/qtbase/mkspecs/features/default_post.prf`
- **Purpose:** Main late-stage project normalization and flag application.
- **Important symbols/config:** target/DESTDIR normalization, breakpad integration, optimization/debug flag selection, linker feature flags, C/C++ standard selection, UTF-8 source, NO_PCH handling.
- **Dependencies:** `resolve_config.prf`, optional `exclusive_builds_post.prf`, many `QMAKE_*` flag vars.
- **Integration role:** Central place where `CONFIG` translates to compiler/linker behavior.
- **Risks/study notes:** Order-sensitive; modifies many global flags, so feature interactions (silent/sdk/simd/ltcg) can be brittle.

## `sources/desktop/qtbase/mkspecs/features/default_pre.prf`
- **Purpose:** Early pre-project defaults before parsing `.pro`.
- **Important symbols/config:** default `CONFIG` baseline, loads `exclusive_builds` and `toolchain`.
- **Dependencies:** `toolchain.prf`.
- **Integration role:** Ensures consistent baseline capabilities and compiler metadata.
- **Risks/study notes:** Returns early when `QMAKE_CXX` missing (configure bootstrap mode).

## `sources/desktop/qtbase/mkspecs/features/designer_defines.prf`
- **Purpose:** Adds designer plugin export define for plugin targets.
- **Important symbols/config:** `plugin:DEFINES += QDESIGNER_EXPORT_WIDGETS`.
- **Dependencies:** `plugin` config.
- **Integration role:** Enables Qt Designer widget plugin symbol export behavior.
- **Risks/study notes:** No effect outside plugin builds.

## `sources/desktop/qtbase/mkspecs/features/device_config.prf`
- **Purpose:** Loads device-specific qmake config for cross/device specs.
- **Important symbols/config:** guard `host_build: return()`, include `qdevice.pri`, initialize `CROSS_COMPILE`.
- **Dependencies:** `$$[QT_HOST_DATA/get]/mkspecs/qdevice.pri`.
- **Integration role:** Early device toolchain parameter injection.
- **Risks/study notes:** Host builds intentionally ignore `-device-option`; can surprise mixed host/target workflows.

## `sources/desktop/qtbase/mkspecs/features/egl.prf`
- **Purpose:** Adds EGL include/libs/defines flags.
- **Important symbols/config:** `QMAKE_INCDIR_EGL`, `QMAKE_LIBS_EGL`, `QMAKE_CFLAGS_EGL`, `QMAKE_DEFINES_EGL`, `QMAKE_LFLAGS_EGL`.
- **Dependencies:** mkspec-provided EGL vars.
- **Integration role:** Simple feature flag to enable EGL usage.
- **Risks/study notes:** Splits public/private libs; link order may matter with platform toolchains.

## `sources/desktop/qtbase/mkspecs/features/exceptions.prf`
- **Purpose:** Forces exceptions enabled.
- **Important symbols/config:** clears `exceptions_off`; appends `QMAKE_*_EXCEPTIONS_ON`; removes `QT_NO_EXCEPTIONS`.
- **Dependencies:** compiler-specific exception flags.
- **Integration role:** Canonical on-switch for exception support.
- **Risks/study notes:** Must be applied consistently with linked libraries built with exception expectations.

## `sources/desktop/qtbase/mkspecs/features/exceptions_off.prf`
- **Purpose:** Forces exceptions disabled.
- **Important symbols/config:** removes `exceptions`, adds `QMAKE_*_EXCEPTIONS_OFF`, defines `QT_NO_EXCEPTIONS`.
- **Dependencies:** compiler support.
- **Integration role:** Off-switch counterpart.
- **Risks/study notes:** ABI/behavior mismatch risk if mixed with exception-using dependencies.

## `sources/desktop/qtbase/mkspecs/features/exclusive_builds.prf`
- **Purpose:** Defines API and variables for mutually exclusive build dimensions.
- **Important symbols/config:** `addExclusiveBuildsProper`, `addExclusiveBuilds`, `QMAKE_EXCLUSIVE_BUILDS`, `QMAKE_DIR_REPLACE*`.
- **Dependencies:** Later processing in `exclusive_builds_post.prf`.
- **Integration role:** Registers build axes (e.g., debug/release, static/shared) and affected dirs.
- **Risks/study notes:** Incorrect `dir_affix`/target settings can cause output collisions.

## `sources/desktop/qtbase/mkspecs/features/exclusive_builds_post.prf`
- **Purpose:** Expands exclusive build axes into concrete build combinations and output-dir rewrites.
- **Important symbols/config:** `combineExclusiveBuilds`, `BUILDS` ordering by priority, per-dir affix replacement logic.
- **Dependencies:** `qt_functions.prf`, definitions from `exclusive_builds.prf`.
- **Integration role:** Makes multi-config outputs coexist and creates aggregate targets.
- **Risks/study notes:** Complex replacement heuristics include compatibility mode; easy to misroute outputs in custom layouts.

## `sources/desktop/qtbase/mkspecs/features/file_copies.prf`
- **Purpose:** Implements generic file/directory copy rules via `COPIES`.
- **Important symbols/config:** validates entries, derives outputs with optional `.base`, adds custom compilers.
- **Dependencies:** `COPIES` struct variables, `QINSTALL`/qmake install helper.
- **Integration role:** Build-time copy/install-like step inside qmake graph.
- **Risks/study notes:** Mixed file+dir entries hard-error; multi-build race workaround skips non-primary pass.

## `sources/desktop/qtbase/mkspecs/features/gc_binaries.prf`
- **Purpose:** Enables section splitting and garbage-collection of unused sections.
- **Important symbols/config:** `QMAKE_CFLAGS_SPLIT_SECTIONS`, `QMAKE_CXXFLAGS_SPLIT_SECTIONS`, `QMAKE_LFLAGS_GCSECTIONS`.
- **Dependencies:** toolchain support (`-ffunction-sections`/`--gc-sections` equivalents).
- **Integration role:** Binary size optimization feature.
- **Risks/study notes:** Can interfere with symbol retention unless keep-alive mechanisms exist.

## `sources/desktop/qtbase/mkspecs/features/gcov.prf`
- **Purpose:** Enables GCC gcov instrumentation.
- **Important symbols/config:** `-fprofile-arcs -ftest-coverage`, cleanup of `.gcno/.gcda`.
- **Dependencies:** GCC/gcov/lcov toolchain.
- **Integration role:** Coverage mode for apps/libs and Qt itself.
- **Risks/study notes:** Runtime-generated `.gcda` placement can be inconvenient; comments document manual post-processing flow.

## `sources/desktop/qtbase/mkspecs/features/include_source_dir.prf`
- **Purpose:** Adds source directory to include path for shadow builds.
- **Important symbols/config:** `!equals(_PRO_FILE_PWD_, $$OUT_PWD):INCLUDEPATH *= .`
- **Dependencies:** Build dir vs source dir relation.
- **Integration role:** Avoids include resolution failures in out-of-tree builds.
- **Risks/study notes:** Can mask missing explicit includes by adding broader include search.

## `sources/desktop/qtbase/mkspecs/features/incredibuild_xge.prf`
- **Purpose:** Injects IncrediBuild markers into commands for VC project generators.
- **Important symbols/config:** `INCREDIBUILD_XGE` list, `EOC` encoded CRLF, command prefix with `Rem IncrediBuild_*`.
- **Dependencies:** `TEMPLATE` vc generators.
- **Integration role:** Enables remote build hints for specific extra compilers.
- **Risks/study notes:** Limited to vcproj-style generation; command text mutation is fragile.

## `sources/desktop/qtbase/mkspecs/features/java.prf`
- **Purpose:** Builds Java sources into JAR using qmake infrastructure (mainly Android-oriented).
- **Important symbols/config:** `TEMPLATE=lib`, `CONFIG += plugin no_plugin_name_prefix`, `javac` extra compiler, `QMAKE_LINK_SHLIB_CMD = jar cf ...`.
- **Dependencies:** `sdk.prf` for Android, `javac`, `ANDROID_JAR_FILE`, classpath vars.
- **Integration role:** Reuses qmake steps while replacing C/C++ compile/link paths with Java flow.
- **Risks/study notes:** Hacky Android compatibility note; forces rebuild (`FORCE`) and disables normal linker flags.

## `sources/desktop/qtbase/mkspecs/features/lex.prf`
- **Purpose:** Adds lex/flex source generation pipeline.
- **Important symbols/config:** `LEX_DIR`, `lexCommands`, name mangling flags, `lex` extra compiler.
- **Dependencies:** `QMAKE_LEX`, optional `flex` behavior detection.
- **Integration role:** Converts `LEXSOURCES` into generated C/C++ sources.
- **Risks/study notes:** POSIX lex fallback relies on moving fixed output filenames; path handling in `LEX_DIR` critical.

## `sources/desktop/qtbase/mkspecs/features/link_ltcg.prf`
- **Purpose:** Adjusts link-time code generation linker flags and carries compile flags into link step.
- **Important symbols/config:** modifies `QMAKE_LFLAGS_LTCG`; CPU-count-based `-flto=N`; `use_c_linker` branch.
- **Dependencies:** `gcc`/`intel_icc`/`clang`, `default_post` flag state.
- **Integration role:** Supports effective LTO linking across compilers.
- **Risks/study notes:** Windows MinGW `-flto=N` explicitly avoided; incorrect propagated flags can break linker invocation.

## `sources/desktop/qtbase/mkspecs/features/link_pkgconfig.prf`
- **Purpose:** Resolves `PKGCONFIG` / `PKGCONFIG_PRIVATE` packages into include/define/cflags/libs.
- **Important symbols/config:** `pkgConfigExecutable()`, `packagesExist()`, parsing of `--cflags`, appending to `LIBS*`.
- **Dependencies:** `pkg-config`, qt_functions helpers.
- **Integration role:** External dependency integration layer.
- **Risks/study notes:** Missing package causes hard error; cflags sanitization strips `-I`/`-D` for separate placement.

## `sources/desktop/qtbase/mkspecs/features/lrelease.prf`
- **Purpose:** Generates `.qm` translation binaries and optionally embeds/installs them.
- **Important symbols/config:** `QMAKE_LRELEASE`, `LRELEASE_DIR`, `QM_FILES`, `embed_translations`, `QM_FILES_INSTALL_PATH`.
- **Dependencies:** `lrelease` tool via `qtPrepareTool`.
- **Integration role:** Internationalization artifact generation pipeline.
- **Risks/study notes:** Non-embedded mode marks outputs `target_predeps no_clean`; install path must be explicit if needed.

## `sources/desktop/qtbase/mkspecs/features/ltcg.prf`
- **Purpose:** High-level LTO/LTCG orchestration for release builds.
- **Important symbols/config:** `no-static-ltcg`, `fat-lto`, `QMAKE_*_LTCG`, tool replacements `QMAKE_AR/NM/RANLIB`, `load(link_ltcg)`.
- **Dependencies:** compiler-specific LTCG support and helper vars.
- **Integration role:** Applies/neutralizes LTCG based on static/shared and tool support.
- **Risks/study notes:** Disables LTCG for static libs if symbol-table toolchain support missing.

## `sources/desktop/qtbase/mkspecs/features/metatypes.prf`
- **Purpose:** Collects moc JSON outputs into consolidated metatype JSON and optionally installs/copies it.
- **Important symbols/config:** `--output-json`, `moc_json_header/source`, `moc_collect_json`, `install_metatypes`.
- **Dependencies:** `moc` via `qtPrepareLibExecTool`, `MOC_DIR`, optional `qt_build_paths`.
- **Integration role:** Generates Qt metatype metadata artifacts used by tooling/runtime.
- **Risks/study notes:** Inserts empty JSON to force rule execution; build-pass differences affect copy/install behavior.

## `sources/desktop/qtbase/mkspecs/features/moc.prf`
- **Purpose:** Core Meta-Object Compiler integration for headers/sources/ObjC headers.
- **Important symbols/config:** tool prep, include path assembly, `moc_predefs` generation, `mocCmdBase`, extra compilers `moc_header/moc_source/moc_objc_header`, `mocclean`, `mocables`.
- **Dependencies:** compiler family detection, `QMAKE_MOC`, optional `moc_predefs`.
- **Integration role:** Fundamental Qt build step generating meta-object code.
- **Risks/study notes:** Platform-specific command-length workaround on Windows; predefs generation skipped for multi-arch UIKit.

## `sources/desktop/qtbase/mkspecs/features/no_debug_info.prf`
- **Purpose:** Strips debug info flags.
- **Important symbols/config:** removes `-Zi` on MSVC or `-g` variants elsewhere.
- **Dependencies:** current flag sets.
- **Integration role:** negative feature to force no-debug-symbol build output.
- **Risks/study notes:** May conflict with features expecting symbol files (breakpad, separate debug).

## `sources/desktop/qtbase/mkspecs/features/permissions.prf`
- **Purpose:** Conditionally links permission plugins based on Info.plist usage-description presence.
- **Important symbols/config:** scans `QT_PLUGINS` of type `permissions`, reads plist via `PlistBuddy`, adds `QTPLUGIN` and `request_flag`.
- **Dependencies:** macOS plist file, `/usr/libexec/PlistBuddy`, plugin metadata.
- **Integration role:** iOS/macOS permission plugin auto-selection safety gate.
- **Risks/study notes:** Silent no-op when plist missing/keys absent; external command dependency.

## `sources/desktop/qtbase/mkspecs/features/plugin_bundle.prf`
- **Purpose:** Forces mac plugin linker mode to bundle.
- **Important symbols/config:** `mac: QMAKE_LFLAGS_PLUGIN = -bundle`.
- **Dependencies:** mac toolchain.
- **Integration role:** Overrides default shared-lib behavior for plugin packaging.
- **Risks/study notes:** Needed for proper plugin semantics on macOS.

## `sources/desktop/qtbase/mkspecs/features/precompile_header.prf`
- **Purpose:** Adds dedicated compiler rule for sources excluded from PCH.
- **Important symbols/config:** `no_pch_compiler` extra compiler using `NO_PCH_SOURCES`.
- **Dependencies:** C++ compiler vars, object dir variables.
- **Integration role:** Ensures non-PCH files still compile with expected flags.
- **Risks/study notes:** Parallel with normal compile rules can duplicate/override objects if source lists are incorrect.

## `sources/desktop/qtbase/mkspecs/features/qgltf.prf`
- **Purpose:** Generates `.qrc` from Qt3D model sources via `qgltf`.
- **Important symbols/config:** `QGLTF_DIR`, compiler `qgltf`, input `QT3D_MODELS`, output resource file.
- **Dependencies:** `qgltf` tool.
- **Integration role:** Asset preprocessing step into Qt resource system.
- **Risks/study notes:** Silent mode adds `-s`; generated resource path layout controlled by `QGLTF_DIR`.

## `sources/desktop/qtbase/mkspecs/features/qlalr.prf`
- **Purpose:** Generates parser sources/headers from QLALR grammar files.
- **Important symbols/config:** parses `%parser/%decl/%impl`, dynamic extra compilers per grammar.
- **Dependencies:** `qlalr` tool, grammar directives.
- **Integration role:** Build-time parser generation.
- **Risks/study notes:** Hard-errors if directives missing; output names driven by grammar metadata.

## `sources/desktop/qtbase/mkspecs/features/qmake_use.prf`
- **Purpose:** Resolves `QMAKE_USE` and `QMAKE_USE_PRIVATE` dependency sets into includes/defines/libs.
- **Important symbols/config:** parses modifiers (`linkonly`, `nolink`), `resolve_depends`, checks `QMAKE_LIBS_<NAME>`.
- **Dependencies:** mkspec-provided `QMAKE_*_<LIB>` vars.
- **Integration role:** Abstract library-use mechanism independent of direct `LIBS` editing.
- **Risks/study notes:** Missing definition is fatal; Android ABI-specific lib selection has fallback behavior.

## `sources/desktop/qtbase/mkspecs/features/qml_debug.prf`
- **Purpose:** Enables QML debug define.
- **Important symbols/config:** `DEFINES += QT_QML_DEBUG`.
- **Dependencies:** None.
- **Integration role:** Compile-time switch for QML debugging.
- **Risks/study notes:** Security/perf considerations if shipped enabled.

## `sources/desktop/qtbase/mkspecs/features/qml_module.prf`
- **Purpose:** Packages QML module files/resources and installs/copies `qmldir` and QML assets.
- **Important symbols/config:** requires `TARGETPATH`; supports `DYNAMIC_QMLDIR`; `builtin_resources` vs `install_qml_files`; Android ABI gating.
- **Dependencies:** `qt_build_paths.prf`, install/copy machinery.
- **Integration role:** Standard module layout under `qml/<TARGETPATH>` and Qt install qml dir.
- **Risks/study notes:** Install decision is build-pass/platform-sensitive; wrong `TARGETPATH` breaks import resolution.

## `sources/desktop/qtbase/mkspecs/features/qml_plugin.prf`
- **Purpose:** Full setup for QML plugins (target naming, install paths, qmltypes workflow).
- **Important symbols/config:** `TEMPLATE=lib`, `CONFIG+=plugin`, URI injection into MOC metadata, optional `qmlplugindump` target, then `load(qml_module)`.
- **Dependencies:** `qt_build_config`, `qt_targets`, `qt_common`, `qml_module`, `qmlplugindump` tool.
- **Integration role:** Main feature for building/installing QML extension plugins.
- **Risks/study notes:** `qmlplugindump` generation intentionally manual/non-cross; target renaming with `CXX_MODULE` can surprise.

## `sources/desktop/qtbase/mkspecs/features/qmltestcase.prf`
- **Purpose:** Configures QML testcases with or without C++ stub.
- **Important symbols/config:** loads `testcase`, sets `QUICK_TEST_SOURCE_DIR`, fallback `check` target with `qmltestrunner`, appends `IMPORTPATH` arguments.
- **Dependencies:** `qml`, `qmltest` modules; platform-specific path semantics.
- **Integration role:** Test harness wiring for Qt Quick tests.
- **Risks/study notes:** Android resource/source-dir behavior differs based on `RESOURCES` presence.

## `sources/desktop/qtbase/mkspecs/features/qt.prf`
- **Purpose:** Core Qt module integration: resolves `QT +=` modules, plugins, defines, includes, libs, rpath, static plugin imports, qml import scanner logic.
- **Important symbols/config:** `qtConfig`, module dependency resolution, `QTPLUGIN` sanitization/autoplugins, `qtProcessModuleFlags`, private-header warning, rpath/rpathlink handling.
- **Dependencies:** module metadata from `qt_*.pri`, `qt_functions`, optional scanners/tools.
- **Integration role:** Central heart of qmake’s Qt-aware behavior.
- **Risks/study notes:** Very high coupling; plugin auto-add and static import codegen can introduce link surprises.

## `sources/desktop/qtbase/mkspecs/features/qt_config.prf`
- **Purpose:** Loads Qt configuration (`qconfig.pri`) and module definition pri files from module paths.
- **Important symbols/config:** `QMAKE_QT_CONFIG`, `QMAKE_MODULE_PATH` construction/reversal, inclusion of `qt_*.pri`.
- **Dependencies:** host-data mkspec files, filesystem module discovery.
- **Integration role:** Bootstraps all `QT.<module>.*` metadata consumed by other features.
- **Risks/study notes:** Missing config falls back with debug message, potentially leading to cascading unknown-module errors later.

## `sources/desktop/qtbase/mkspecs/features/qt_functions.prf`
- **Purpose:** Shared function library for target suffixing, tool wrapping, env setup, pkg-config handling, recursive targets, feature checks.
- **Important symbols/config:** `qtPlatformTargetSuffix`, `qt5LibraryTarget`, `qtPrepareTool`, `qtAddTargetEnv`, `pkgConfigExecutable`, `packagesExist`, `prepareRecursiveTarget`, `qtConfig`.
- **Dependencies:** module metadata, host OS behaviors, external tools.
- **Integration role:** Foundational utility layer used across most feature files.
- **Risks/study notes:** Env-wrapper script generation and cross-compile pkg-config logic are critical and easy to misconfigure.

## `sources/desktop/qtbase/mkspecs/features/resolve_config.prf`
- **Purpose:** Normalizes static/shared and debug/release config states; registers exclusivity.
- **Important symbols/config:** maps `staticlib/dll/shared/static`, calls `addExclusiveBuilds`, Xcode-specific suffix handling.
- **Dependencies:** `exclusive_builds.prf`, `qtConfig`.
- **Integration role:** Canonical config resolution before target/path resolution.
- **Risks/study notes:** Generator-specific branches (Xcode vs others) can diverge behavior.

## `sources/desktop/qtbase/mkspecs/features/resolve_target.prf`
- **Purpose:** Computes fully resolved output target path/name (`QMAKE_RESOLVED_TARGET`) including platform/version/bundle rules.
- **Important symbols/config:** handles win/mac/unix templates, plugin/framework/app bundles, version suffixes.
- **Dependencies:** `resolve_config.prf`, optional `exclusive_builds_post.prf`.
- **Integration role:** Used by features needing concrete artifact path (breakpad, tests, install helpers).
- **Risks/study notes:** Complex naming logic; mismatch with downstream install/link assumptions is a common source of issues.

## `sources/desktop/qtbase/mkspecs/features/resources.prf`
- **Purpose:** Integrates `rcc` resource compilation, including big-resource two-pass mode.
- **Important symbols/config:** `QMAKE_RCC`, `QMAKE_RESOURCE_FLAGS`, `qtFlattenResources`, `qtEnsurePluginResourcesCpp`, `rcc` extra compiler.
- **Dependencies:** `resources_functions.prf`, `rcc` tool, zstd feature check.
- **Integration role:** Converts `RESOURCES` into C++/object artifacts for linking.
- **Risks/study notes:** Two-pass mode is toolchain/generator-conditioned; wrong flags can desync dependency discovery.

## `sources/desktop/qtbase/mkspecs/features/resources_functions.prf`
- **Purpose:** Resource helper functions: XML escaping, synthetic qrc generation, plugin resource init C++ generation.
- **Important symbols/config:** `xml_escape`, `qtFlattenResources`, `qtEnsurePluginResourcesCpp`.
- **Dependencies:** file operations, `RESOURCES` struct conventions.
- **Integration role:** Expands convenience resource declarations and ensures static plugin resource init linkage.
- **Risks/study notes:** Auto-generated qrc aliasing outside source tree collapses path to basename intentionally.

## `sources/desktop/qtbase/mkspecs/features/rtti.prf`
- **Purpose:** Enables RTTI flags.
- **Important symbols/config:** removes `rtti_off`, adds `QMAKE_*_RTTI_ON`.
- **Dependencies:** compiler flags.
- **Integration role:** RTTI on-switch.
- **Risks/study notes:** Must align with dependency ABI expectations.

## `sources/desktop/qtbase/mkspecs/features/rtti_off.prf`
- **Purpose:** Disables RTTI and marks no dynamic cast.
- **Important symbols/config:** removes `rtti`, adds `QMAKE_*_RTTI_OFF`, `DEFINES += QT_NO_DYNAMIC_CAST`.
- **Dependencies:** compiler support.
- **Integration role:** RTTI off-switch.
- **Risks/study notes:** Code using dynamic_cast/typeid may break at compile/runtime semantics.

## `sources/desktop/qtbase/mkspecs/features/sanitizer.prf`
- **Purpose:** Applies sanitizer flags (ASan/MSan/TSan/UBSan/Fuzzer no-link) and Android ASan runtime wrapping.
- **Important symbols/config:** `sanitize_*` scopes, `QMAKE_SANITIZE_*`, Android `wrap.sh`, `libclang_rt` install.
- **Dependencies:** compiler runtime files, NDK layout, `ANDROID_TARGET_ARCH`.
- **Integration role:** Central sanitizer enablement feature.
- **Risks/study notes:** Android ASan only supports selected ABIs; dynamic discovery of clang runtime version is fragile.

## `sources/desktop/qtbase/mkspecs/features/silent.prf`
- **Purpose:** Reduces build command verbosity by wrapping compiler/linker commands with echo/minimal output.
- **Important symbols/config:** rewrites `QMAKE_CC`, `QMAKE_CXX`, `QMAKE_LINK`, `QMAKE_LINK_SHLIB`.
- **Dependencies:** non-xcode generator.
- **Integration role:** UX/log-noise control.
- **Risks/study notes:** Order-sensitive; `default_post` intentionally processes it late.

## `sources/desktop/qtbase/mkspecs/features/simd.prf`
- **Purpose:** Adds per-ISA specialized compile rules and optional ISA profile logic.
- **Important symbols/config:** `addSimdCompiler`, many ISA configs (SSE/AVX/NEON/etc), `addSimdArch(haswell)`, `addAvx512Profile`.
- **Dependencies:** `qt_build_config.prf`, `QT_CPU_FEATURES`, compiler flags per ISA.
- **Integration role:** Enables mixed baseline + feature-specific object generation.
- **Risks/study notes:** Large surface area; mis-specified flags or source grouping can cause duplicated symbols or unsupported-instruction crashes.

## `sources/desktop/qtbase/mkspecs/features/spec_post.prf`
- **Purpose:** Post-mkspec normalization for platform/compiler classification and shell/tool command defaults.
- **Important symbols/config:** derives `QMAKE_PLATFORM`, `QMAKE_COMPILER`, sets `QMAKE_*` file ops and null device commands.
- **Dependencies:** `MAKEFILE_GENERATOR`, host OS, shell availability.
- **Integration role:** Establishes low-level command vocabulary used everywhere.
- **Risks/study notes:** Bad or incomplete mkspec metadata leads to fallback guesses/warnings or hard errors.

## `sources/desktop/qtbase/mkspecs/features/spec_pre.prf`
- **Purpose:** Pre-mkspec baseline of extensions, modifiers, path separators, and default CONFIG/QT.
- **Important symbols/config:** file extension vars, `QMAKE_EXT_OBJ`, `QMAKE_SH` discovery on Windows, initial `CONFIG`, `QT = core gui`.
- **Dependencies:** host OS and PATH.
- **Integration role:** Earliest foundational defaults before spec load.
- **Risks/study notes:** Windows shell detection (`sh.exe`) affects later command style behavior.

## `sources/desktop/qtbase/mkspecs/features/static_runtime.prf`
- **Purpose:** Forces static runtime linkage.
- **Important symbols/config:** MSVC `-MD`→`-MT` rewrite; MinGW `QMAKE_LFLAGS += -static`.
- **Dependencies:** compiler family.
- **Integration role:** Runtime linkage policy toggle.
- **Risks/study notes:** Static runtime can increase binary size and complicate plugin/shared boundary behavior.

## `sources/desktop/qtbase/mkspecs/features/testcase.prf`
- **Purpose:** Full test/benchmark target wiring, execution command setup, install/testdata behavior, platform-specific runners.
- **Important symbols/config:** `check`/`benchmark` commands, `qtAddTargetEnv`, Android runner path, `TESTDATA`/`GENERATED_TESTDATA`/`TEST_HELPER_INSTALLS`, `builtin_testdata`.
- **Dependencies:** `qt_functions`, `resolve_target`, platform tool helpers.
- **Integration role:** Standardized Qt test execution/install framework.
- **Risks/study notes:** Many conditionals; helper/testdata install paths are easy to misconfigure in unusual directory layouts.

## `sources/desktop/qtbase/mkspecs/features/testcase_targets.prf`
- **Purpose:** Guarantees standard `check` and `benchmark` targets exist for all projects.
- **Important symbols/config:** recursive setup for `subdirs`, `depends = first` otherwise.
- **Dependencies:** `prepareRecursiveTarget` from `qt_functions`.
- **Integration role:** Uniform target names across tree.
- **Risks/study notes:** Minimal; mostly target plumbing.

## `sources/desktop/qtbase/mkspecs/features/testcocoon.prf`
- **Purpose:** Integrates TestCocoon instrumentation by replacing GCC tool commands with `cs*` variants and options.
- **Important symbols/config:** `TESTCOCOON_COVERAGE_OPTIONS`, post-link `.csmes` move, tool substitutions on `*-g++*`.
- **Dependencies:** `resolve_target`, TestCocoon tools, GCC-like specs.
- **Integration role:** Alternative coverage/instrumentation workflow.
- **Risks/study notes:** Explicitly unsupported for non-GCC specs; command rewriting is invasive.

## `sources/desktop/qtbase/mkspecs/features/testlib_defines.prf`
- **Purpose:** Defines testcase build dir macro.
- **Important symbols/config:** `QT_TESTCASE_BUILDDIR` with platform-appropriate quoting.
- **Dependencies:** `OUT_PWD`.
- **Integration role:** Runtime test code can discover build directory.
- **Risks/study notes:** Quote handling differs for vc templates vs others.

## `sources/desktop/qtbase/mkspecs/features/toolchain.prf`
- **Purpose:** Detects compiler macros/versions, default include/lib paths, cross-toolchain environment, and caches results.
- **Important symbols/config:** `qtVariablesFrom*`, compiler macro caching, `QMAKE_COMPILER_DEFINES`, default path extraction logic for gcc/ghs/msvc/msvc_cross.
- **Dependencies:** compiler executables, platform SDK scripts, registry/vswhere on Windows.
- **Integration role:** Critical auto-detection backbone consumed by moc, flags, and many features.
- **Risks/study notes:** Most failure-prone feature; external tool output parsing and SDK script behavior are brittle.

## `sources/desktop/qtbase/mkspecs/features/uic.prf`
- **Purpose:** Integrates `uic` conversion of `.ui` forms to headers.
- **Important symbols/config:** `QMAKE_UIC`, `UI_DIR`, `uic` extra compiler with dep scanning.
- **Dependencies:** `uic` tool.
- **Integration role:** Qt Widgets UI code generation.
- **Risks/study notes:** Adds generated include path only when `FORMS` non-empty.

## `sources/desktop/qtbase/mkspecs/features/use_c_linker.prf`
- **Purpose:** Switches link steps to C linker when defined.
- **Important symbols/config:** `QMAKE_LINK = QMAKE_LINK_C`, optional `QMAKE_LINK_SHLIB` replacement.
- **Dependencies:** `QMAKE_LINK_C`, `QMAKE_LINK_C_SHLIB`.
- **Integration role:** Useful for C-centric targets or specific linker behavior.
- **Risks/study notes:** Rewrites shared-lib command regex; can mismatch custom link command forms.

## `sources/desktop/qtbase/mkspecs/features/vxworks.prf`
- **Purpose:** Implements VxWorks “munch” post-link processing for static ctor/dtor registration.
- **Important symbols/config:** `VXWORKS_MUNCH_TOOL`, generated `_ctdt.c/.o`, post-link command injection, optional dummy `.a` for shared libs.
- **Dependencies:** VxWorks toolchain utilities (`munch.tcl`, `nm/ddump`), env `WIND_BASE`.
- **Integration role:** Platform-specific required binary fixup step.
- **Risks/study notes:** Missing tool is fatal; highly platform/toolchain-script dependent.

## `sources/desktop/qtbase/mkspecs/features/warn_off.prf`
- **Purpose:** Disables warning-on mode and applies warning-off flags.
- **Important symbols/config:** `CONFIG -= warn_on`, add `QMAKE_CFLAGS_WARN_OFF`/`QMAKE_CXXFLAGS_WARN_OFF`.
- **Dependencies:** compiler flag vars.
- **Integration role:** Warning policy control.
- **Risks/study notes:** Can hide actionable diagnostics.

## `sources/desktop/qtbase/mkspecs/features/warn_on.prf`
- **Purpose:** Enables warning-on mode and applies warning flags.
- **Important symbols/config:** `CONFIG -= warn_off`, add `QMAKE_CFLAGS_WARN_ON`/`QMAKE_CXXFLAGS_WARN_ON`.
- **Dependencies:** compiler flag vars.
- **Integration role:** Default warning policy reinforcement.
- **Risks/study notes:** Aggressive flags may break warnings-as-errors workflows if combined with `-Werror`.

## `sources/desktop/qtbase/mkspecs/features/wayland-scanner.prf`
- **Purpose:** Generates Wayland protocol C headers/code and QtWayland wrapper headers/code.
- **Important symbols/config:** scanners for server/client/system protocol sets, `qtwaylandscanner` tool, outputs `wayland-*` and `qwayland-*`.
- **Dependencies:** `QMAKE_WAYLAND_SCANNER`, `qtwaylandscanner`, protocol XML inputs.
- **Integration role:** Protocol binding generation layer for QtWayland modules/plugins.
- **Risks/study notes:** `_SYSTEM` semantics avoid generating C code to prevent symbol replacement conflicts.

## `sources/desktop/qtbase/mkspecs/features/xctest.prf`
- **Purpose:** Adds XCTest framework linkage for app targets.
- **Important symbols/config:** `load(sdk)`, `-F.../Developer/Library/Frameworks -weak_framework XCTest`.
- **Dependencies:** Apple SDK platform path.
- **Integration role:** Makes unit-test app binaries linkable outside Xcode heuristics.
- **Risks/study notes:** Weak-linking used; requires correct SDK path population.

## `sources/desktop/qtbase/mkspecs/features/yacc.prf`
- **Purpose:** Adds yacc/bison generation pipeline for `YACCSOURCES`.
- **Important symbols/config:** `yaccCommands`, mangle/header/source output handling, two-step declaration/implementation extra compilers.
- **Dependencies:** `QMAKE_YACC`, naming vars, move/delete commands.
- **Integration role:** Parser generation analogous to lex integration.
- **Risks/study notes:** Relies on predictable yacc output filenames; custom flags must maintain consistency.

