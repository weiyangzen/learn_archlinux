# Research: sources/desktop/qtbase/src/corelib/Qt6AndroidDynamicFeatureHelpers.cmake

Source group: `group-014133-b0ac0c7fe5e8`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/desktop/qtbase/src/corelib/CMakeLists.txt`

**Purpose**  
Defines and configures the `Qt::Core` module build: base sources, feature/platform-conditional sources, compile/link options, generated artifacts, deployment helpers, and install/export metadata.

**Important symbols/configuration**  
- `qt_internal_add_module(Core ...)` is the central declaration for QtCore, including hundreds of source/header units across `global`, `io`, `kernel`, `thread`, `text`, `time`, `tools`, etc.  
- Early `qt_find_package(...)` for `WrapPCRE2` and `WrapZLIB`, with SBOM enrichment via `qt_internal_extend_sbom`.  
- Platform-specific `EXTRA_CMAKE_FILES` for Android, OHOS, WASM helper macros.  
- Build-shaping knobs: `NO_UNITY_BUILD_SOURCES`, `NO_PCH_SOURCES`, `DEFINES`, `PRECOMPILED_HEADER`, `POLICIES`, `ELF_LINKER_DYNAMIC_LIST`.  
- Manual meta-object flow for `qobject`: `SKIP_AUTOMOC`, `qt_manual_moc`, then `qt6_extract_metatypes`.  
- Large matrix of `qt_internal_extend_target(Core CONDITION ...)` blocks controls optional features (`QT_FEATURE_*`) and OS/compiler handling.  
- Android/OHOS permissions and deploy finalizers are wired here for `Core`.  
- Internal function `qt_internal_library_deprecation_level()` generates `qtdeprecationdefinitions.h` from `QT_DISABLE_DEPRECATED_UP_TO`.

**Dependencies**  
- Direct packages/libs include `WrapZLIB`, optional `WrapPCRE2`, `Threads::Threads`, `WrapAtomic`, `WrapBacktrace`, ICU, OpenSSL wrapper, `uring`, `PkgConfig::Libsystemd`, OS frameworks (Apple), and many platform system libs (Windows/UNIX).  
- Depends on Qt internal targets/macros such as `Qt::GlobalConfigPrivate`, `Qt::Platform`, `qmodule_pri`, and numerous Qt CMake internals.

**Integration role**  
This file is the authoritative composition root for QtCore in qtbase: it decides what code exists in a given build configuration, what ABI/export behavior applies, and what deployment metadata/tools are attached.

**Risks**  
- Very high conditional complexity; easy to break one platform/feature combination while fixing another.  
- Manual/static ordering constraints (`qsimd.cpp`, `qhash.cpp`) are fragile if reordered.  
- Generator-expression-heavy conditional logic and feature gates can create non-obvious config-time vs generate-time behavior differences.  
- Mixed legacy/transition notes (`Qt7: remove`, deprecation compatibility) increase maintenance burden.

**Study notes**  
Focus first on: `qt_internal_add_module(Core)`, manual MOC/metatype path, Android finalizer hooks, and `QT_FEATURE_*` extension clusters (`thread`, `timezone`, `filesystemwatcher`, `process`, `permissions`, `icu`).

---

## FILE: `sources/desktop/qtbase/src/corelib/Qt6AndroidDynamicFeatureHelpers.cmake`

**Purpose**  
Implements Android dynamic-feature module deployment for Qt’s modern Gradle bundle flow.

**Important symbols/configuration**  
- `_qt_internal_android_add_dynamic_feature_deployment(target)` validates and processes each feature target.  
- Enforces feature target constraints: must be non-imported `SHARED_LIBRARY`, and not already another Android target type.  
- Marks target as `_qt_android_target_type=DYNAMIC_FEATURE`, applies default Gradle source-set properties, generates module `build.gradle` and manifest, and copies built `.so` into feature deployment tree.  
- `_qt_internal_android_generate_dynamic_feature_names(target)` generates `res/values/feature_names.xml` and copies it into deployment output.

**Dependencies**  
Relies on helpers in Android Gradle/macros modules for template resolution, deployment directory resolution, gradle generation, and copy/dependency wiring.

**Integration role**  
Acts as the dynamic-feature extension layer invoked by Android finalization; it bridges CMake targets to per-feature Gradle module artifacts.

**Risks**  
- Strict target-type checks can fail late for mis-modeled feature targets.  
- Output naming fallback (`OUTPUT_NAME`/`SUFFIX`) may be sensitive to uncommon target naming conventions.  
- Depends on build-tree copy steps and target ordering; missing dependencies can produce stale feature payloads.

**Study notes**  
Trace call path from `_qt_internal_android_executable_finalizer` to this file to understand when feature modules are materialized versus app module generation.

---

## FILE: `sources/desktop/qtbase/src/corelib/Qt6AndroidGradleHelpers.cmake`

**Purpose**  
Provides the modern Android Gradle deployment pipeline: template discovery, manifest/Gradle generation, resource/library copying, dependency scanning, packaging targets (`apk`/`aab`), signing, and QML bundle handling.

**Important symbols/configuration**  
- Template system: `_qt_internal_android_get_template_path`, `_qt_internal_android_read_template`.  
- Build script generation: `_qt_internal_android_generate_bundle_settings_gradle`, `_qt_internal_android_generate_target_build_gradle`, `_qt_internal_android_generate_target_android_manifest`, `_qt_internal_android_generate_bundle_gradle_properties`, `_qt_internal_android_generate_bundle_local_properties`.  
- Packaging pipeline orchestrator: `_qt_internal_android_prepare_gradle_build`.  
- Package targets: `_qt_internal_android_add_gradle_build`, `_qt_internal_android_get_output_package_name`, `_qt_internal_android_sign_package`.  
- Deployment/copy subsystems for app binary, stdlib, extra libs/plugins, non-Qt linked libs, Qt module/plugin dependencies, QML plugin/module discovery (`qmlimportscanner`) and RCC bundle creation.  
- `libs.xml` assembly is centralized via `_qt_internal_android_append_to_libs_xml_section` and `_qt_internal_android_generate_libs_xml`.

**Dependencies**  
- Uses Android SDK/NDK tools (`gradlew`, `apksigner`, `jarsigner`), Qt tools (`qmlimportscanner`, `rcc`), and many internal Qt CMake helpers from Android macros/core infrastructure.  
- Consumes target properties like `_qt_android_*`, `QT_ANDROID_*`, QML metadata properties, and plugin/module dependency properties.

**Integration role**  
Core implementation of Qt’s CMake-to-Gradle bridge for Android modern bundle mode; this is where deployment graph and artifact assembly are concretely built.

**Risks**  
- Heavy generator-expression usage and property indirection can make failures hard to diagnose.  
- Copy/deploy logic assumes specific path/layout conventions; custom project layouts may trigger warnings/errors.  
- Dependency auto-discovery for extra plugins/genex forms is partial and warns on unsupported expressions.  
- Tool availability (`qmlimportscanner`, `rcc`, signing tools) degrades behavior or fails packaging.

**Study notes**  
Start with `_qt_internal_android_prepare_gradle_build`, then inspect: `target build.gradle generation`, `libs.xml population`, `Qt dependency copy`, and `qmlimportscanner -> qml bundle` path.

---

## FILE: `sources/desktop/qtbase/src/corelib/Qt6AndroidMacros.cmake`

**Purpose**  
Defines Android-facing Qt CMake macros for deployment settings, APK/AAB/AAR targets, multi-ABI orchestration, executable finalization hooks, and compatibility wrappers (Qt6 + versionless APIs).

**Important symbols/configuration**  
- Legacy deployment path: `qt6_android_generate_deployment_settings`, `qt6_android_add_apk_target`, `androiddeployqt` invocation and depfile logic.  
- Modern-vs-legacy branch in `_qt_internal_android_executable_finalizer`: modern bundle uses Gradle helpers; legacy uses deployment JSON + `androiddeployqt`.  
- Multi-ABI framework: `_qt_internal_configure_android_multiabi_target`, ABI external projects/steps, toolchain path discovery, ABI selection variables (`QT_ANDROID_ABIS`, `QT_DEFAULT_ANDROID_ABIS`, `QT_ANDROID_BUILD_ALL_ABIS`).  
- Path normalization/policy handling: `_qt_internal_android_format_deployment_paths` tied to policy `QTP0002`.  
- Utility APIs for permissions, arch suffix, runner wrapper generation, global targets (`apk`, `aab`, `aar`).

**Dependencies**  
- Depends on CMake features like `cmake_language(DEFER)`, custom targets/commands, generator expressions, and Android toolchain variables.  
- Integrates with Gradle helpers and permission helpers; also references Qt host/install path metadata and internal collection utilities.

**Integration role**  
This is the high-level Android entrypoint layer for QtCore CMake behavior: it chooses packaging strategy, schedules finalizers, and wires project-level Android build targets.

**Risks**  
- Coexistence of modern and deprecated legacy flows increases branching complexity and migration edge cases.  
- Multi-ABI external-project orchestration is sensitive to generator/toolchain setup and can produce non-obvious build ordering issues.  
- Variable/property-driven behavior can silently diverge between project types (Qt build, standalone tests, user projects).

**Study notes**  
Map end-to-end from `_qt_internal_add_android_executable_finalizer` to `_qt_internal_android_executable_finalizer`, then separately study multi-ABI step generation and legacy `androiddeployqt` path.

---

## FILE: `sources/desktop/qtbase/src/corelib/Qt6AndroidPermissionHelpers.cmake`

**Purpose**  
Stores, converts, and merges Android permission declarations associated with CMake targets.

**Important symbols/configuration**  
- `_qt_internal_add_android_permission(target NAME ... ATTRIBUTES ...)` encodes permission entries into `QT_ANDROID_PERMISSIONS`.  
- `_qt_internal_android_convert_permissions(out_var target type)` renders permissions into `JSON`, `XML`, or `DEPENDENCIESXML` formats.  
- `_qt_internal_android_collect_permissions(target SOURCE_TARGETS ...)` merges permissions from dependency/plugin targets without duplicates.

**Dependencies**  
Uses target properties and string/list transforms only; consumed by manifest generation and deployment settings generation in Android helper modules.

**Integration role**  
Acts as the permission data adapter between CMake target metadata and Android artifacts (`AndroidManifest.xml`, androiddeployqt JSON, dependency XML).

**Risks**  
- Custom encoded permission-entry format is brittle; malformed escaping or odd attribute pairing causes hard failures.  
- `DEPENDENCIESXML` path builds plain strings (not genex), so call timing/scope correctness matters.

**Study notes**  
Verify permission entry encoding assumptions wherever `QT_ANDROID_PERMISSIONS` is set externally; this is a common source of subtle formatting bugs.

