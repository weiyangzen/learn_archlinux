# Research: sources/desktop/qtbase/src/corelib/doc/src/cmake/qt_add_android_dynamic_feature_java_source_dirs.qdoc

Source group: `group-014190-7abd454024f7`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/desktop/qtbase/src/corelib/doc/src/cmake/cmake-commands.qdoc`
- **Purpose:** Group/index page for Qt6 Core CMake commands (`cmake-commands-qtcore`).
- **Important symbols/config:** `find_package(Qt6 REQUIRED COMPONENTS Core)` is the activation point for command availability.
- **Dependencies:** Relies on Qt qdoc grouping and cross-linking to “CMake Command Reference”.
- **Integration role:** Anchor node that other command docs attach to.
- **Risks/study notes:** No command semantics here; purely navigational metadata.

### `sources/desktop/qtbase/src/corelib/doc/src/cmake/cmake-configure-variables.qdoc`
- **Purpose:** Configure-time variable reference for Qt6 Core (not deploy-script-time variables).
- **Important symbols/config:** Major clusters:
  - Android build/deploy: `QT_ANDROID_*`, `ANDROID_*`, `QT_PATH_ANDROID_ABI_<ABI>`, signing toggles, multi-ABI forwarding.
  - Cross-compile/tooling: `QT_HOST_PATH`.
  - iOS fallback behavior controls: `QT_NO_SET_XCODE_*`.
  - Deploy verbosity/script bootstrap: `QT_ENABLE_VERBOSE_DEPLOYMENT`, `QT_DEPLOY_SUPPORT`.
  - Project/i18n defaults: `QT_NO_STANDARD_PROJECT_SETUP`, `QT_I18N_*`, `QT_IOS_LAUNCH_SCREEN`.
- **Dependencies:** Tied heavily to `qt_add_executable()`, `qt_finalize_target()`, `qt_finalize_project()`, `androiddeployqt`, and CMake version behavior.
- **Integration role:** Central contract for configure-time knobs consumed by Qt CMake macros and target finalization.
- **Risks/study notes:** High risk of phase confusion (configure-time vs deploy-time). Many vars are platform- and version-gated; precedence rules (`QT_ANDROID_BUILD_ALL_ABIS` over `QT_ANDROID_ABIS`, CLI overrides) matter.

### `sources/desktop/qtbase/src/corelib/doc/src/cmake/cmake-deploy-variables.qdoc`
- **Purpose:** Deploy-script-time variable reference (runtime deployment phase).
- **Important symbols/config:** `QT_DEPLOY_PREFIX`, `QT_DEPLOY_*_DIR`, `QT_DEPLOY_IGNORED_LIB_DIRS`.
- **Dependencies:** Used by deploy APIs like `qt_deploy_runtime_dependencies()` and scripts that include `QT_DEPLOY_SUPPORT`.
- **Integration role:** Defines install/deploy destination layout abstraction to avoid hardcoded paths.
- **Risks/study notes:** Paths are prefix-relative and may be relative/absolute; macOS app bundle semantics differ (several vars not meaningful there).

### `sources/desktop/qtbase/src/corelib/doc/src/cmake/cmake-properties.qdoc`
- **Purpose:** Full property reference for Qt Core CMake integration (target/source/global).
- **Important symbols/config:** 
  - Android target properties: dependency packaging, SDK versions, package identity, ABIs, build dir, no-deploy-libs, etc.
  - Cross-platform target behavior: `QT_NO_ENTRYPOINT`, `QT_NO_UTF8_SOURCE`, `QT_RESOURCE_PREFIX`.
  - Source properties: `QT_RESOURCE_ALIAS`, `QT_DISCARD_FILE_CONTENTS`.
  - WASM properties: pthread pool and memory sizing.
  - Global property: `QT_TARGETS_FOLDER`.
- **Dependencies:** Consumed by `qt_finalize_target()`, `qt_android_generate_deployment_settings()`, resource/QML tooling, Emscripten settings.
- **Integration role:** Property-level API surface that fine-tunes Qt macro behavior after target creation.
- **Risks/study notes:** Many properties are read-only or overwritten (`QT_ANDROID_DEPLOYMENT_SETTINGS_FILE`, `QT_ANDROID_BUILD_DIR`); incorrect Android packaging/property precedence can break startup.

### `sources/desktop/qtbase/src/corelib/doc/src/cmake/cmake-standard-properties.qdoc`
- **Purpose:** Documents CMake standard property `AUTOGEN_BETTER_GRAPH_MULTI_CONFIG` in Qt context.
- **Important symbols/config:** Property enabled by default since Qt 6.8; older Qt requires manual enablement and compatibility patches.
- **Dependencies:** Affects `qt_extract_metatypes` and `qt_add_qml_module` behavior in multi-config generators.
- **Integration role:** Performance/correctness tuning for multi-config build graph.
- **Risks/study notes:** Enabling on older Qt without backports can cause build errors.

### `sources/desktop/qtbase/src/corelib/doc/src/cmake/qt_add_android_dynamic_feature_java_source_dirs.qdoc`
- **Purpose:** Adds Java/Kotlin source dirs for Android dynamic feature builds.
- **Important symbols/config:** `qt_add_android_dynamic_feature_java_source_dirs(target [SOURCE_DIRS ...])`.
- **Dependencies:** Intended with `qt6_add_android_dynamic_features()`.
- **Integration role:** Extends Android feature-module source inclusion.
- **Risks/study notes:** Narrow scope; requires dynamic feature workflow already in place.

### `sources/desktop/qtbase/src/corelib/doc/src/cmake/qt_add_android_permission.qdoc`
- **Purpose:** Adds/overrides Android manifest permissions via CMake.
- **Important symbols/config:** `NAME <permission-name>`, optional `ATTRIBUTES ...`; requires manifest placeholder `<!-- %%INSERT_PERMISSIONS -->`.
- **Dependencies:** Android manifest templating + deployment settings generation path.
- **Integration role:** Declarative permission injection without manual manifest edits.
- **Risks/study notes:** Missing placeholder disables effect; can unintentionally override module defaults.

### `sources/desktop/qtbase/src/corelib/doc/src/cmake/qt_add_big_resources.qdoc`
- **Purpose:** Compile large resources directly to object files.
- **Important symbols/config:** `qt_add_big_resources(<VAR> ... [OPTIONS ...])`; requires source with `SKIP_AUTORCC ON`.
- **Dependencies:** `rcc`; consumer target must include generated object files.
- **Integration role:** Optimization path for very large resource sets.
- **Risks/study notes:** Unsupported on iOS; misuse can confuse Qt Creator/source tracking.

### `sources/desktop/qtbase/src/corelib/doc/src/cmake/qt_add_binary_resources.qdoc`
- **Purpose:** Build `.rcc` binary resource artifact as a custom target.
- **Important symbols/config:** `DESTINATION`, `OPTIONS`; output defaults to `${CMAKE_CURRENT_BINARY_DIR}/${target}.rcc`.
- **Dependencies:** `rcc`.
- **Integration role:** External/late-loaded resource packaging.
- **Risks/study notes:** Produces separate artifact, not implicit static embedding.

### `sources/desktop/qtbase/src/corelib/doc/src/cmake/qt_add_executable.qdoc`
- **Purpose:** Create/finalize Qt application targets with platform-aware behavior.
- **Important symbols/config:** `MANUAL_FINALIZATION`, Android MODULE semantics, automatic `Qt::Core` linkage.
- **Dependencies:** `qt_finalize_target()`, `qt_finalize_project()`, CMake version (3.19 deferral model).
- **Integration role:** Primary app entry command in Qt CMake API.
- **Risks/study notes:** Finalization timing is critical (especially Android properties set pre-finalization); older CMake needs explicit project finalization.

### `sources/desktop/qtbase/src/corelib/doc/src/cmake/qt_add_library.qdoc`
- **Purpose:** Qt wrapper over `add_library()` with Qt-specific type policy and finalization.
- **Important symbols/config:** library type default tied to Qt build (and policy `QTP0003`/`BUILD_SHARED_LIBS` since 6.7), `MANUAL_FINALIZATION`.
- **Dependencies:** `qt_finalize_target()`, policy system.
- **Integration role:** Consistent library creation aligned with Qt distribution mode.
- **Risks/study notes:** Behavior differs from plain CMake defaults; policy/version interaction can surprise mixed codebases.

### `sources/desktop/qtbase/src/corelib/doc/src/cmake/qt_add_plugin.qdoc`
- **Purpose:** Defines Qt plugin targets with metadata/import infrastructure.
- **Important symbols/config:** `CLASS_NAME`, `OUTPUT_TARGETS`, `MANUAL_FINALIZATION`; `SHARED` maps to CMake `MODULE` for runtime loading semantics.
- **Dependencies:** `qt_finalize_target()`, static plugin initializer targets, install/export logic.
- **Integration role:** Canonical plugin creation path for static/dynamic plugin lifecycles.
- **Risks/study notes:** Static plugin auxiliary targets must be installed/exported if consumers link externally.

### `sources/desktop/qtbase/src/corelib/doc/src/cmake/qt_add_resources.qdoc`
- **Purpose:** Main resource compilation API (target-based and variable-based signatures).
- **Important symbols/config:** `PREFIX`, `BASE`, `LANG`, `BIG_RESOURCES`, `DISCARD_FILE_CONTENTS`, `OUTPUT_TARGETS`, `OPTIONS`.
- **Dependencies:** `rcc`, `QT_RESOURCE_PREFIX`, source property `QT_RESOURCE_ALIAS`.
- **Integration role:** Core embedding mechanism for assets into targets.
- **Risks/study notes:** Resource name uniqueness required across link closure (important for static builds); not a QML cache compiler substitute.

### `sources/desktop/qtbase/src/corelib/doc/src/cmake/qt_add_win_app_sdk.qdoc`
- **Purpose:** Integrates Windows App SDK headers/libs into target.
- **Important symbols/config:** optional propagation scope (`PRIVATE|PUBLIC|INTERFACE`) since 6.10.
- **Dependencies:** MSVC environment, NuGet-provided SDK artifacts, `cppwinrt.exe`.
- **Integration role:** Bridge for unmanaged C++ apps consuming Windows App SDK.
- **Risks/study notes:** Unsupported off MSVC; propagation choice affects transitive linkage contract.

### `sources/desktop/qtbase/src/corelib/doc/src/cmake/qt_allow_non_utf8_sources.qdoc`
- **Purpose:** Disable forced UTF-8 source treatment on specific targets (Windows compilers).
- **Important symbols/config:** `qt_allow_non_utf8_sources(target)`.
- **Dependencies:** Related target property `QT_NO_UTF8_SOURCE`; compiler-specific flags.
- **Integration role:** Compatibility escape hatch for legacy source encodings.
- **Risks/study notes:** Does not alter runtime string encoding expectations in Qt APIs.

### `sources/desktop/qtbase/src/corelib/doc/src/cmake/qt_android_add_apk_target.qdoc`
- **Purpose:** Legacy command to create `_make_apk/_make_aab/_make_aar` targets.
- **Important symbols/config:** Deprecated since 6.5; uses `QT_ANDROID_DEPLOYMENT_SETTINGS_FILE`; global aggregation targets `apk/aab/aar`.
- **Dependencies:** `androiddeployqt`, deployment settings generation.
- **Integration role:** Historical Android packaging path superseded by `qt_add_executable()`.
- **Risks/study notes:** Deprecated API; avoid for new projects.

### `sources/desktop/qtbase/src/corelib/doc/src/cmake/qt_android_apply_arch_suffix.qdoc`
- **Purpose:** Legacy helper to set architecture-specific binary suffix.
- **Important symbols/config:** Writes target `SUFFIX`.
- **Dependencies:** Android multi-arch install scenarios.
- **Integration role:** Historical helper, now superseded.
- **Risks/study notes:** Deprecated since 6.5; prefer modern target creation commands.

### `sources/desktop/qtbase/src/corelib/doc/src/cmake/qt_android_generate_deployment_settings.qdoc`
- **Purpose:** Generates `androiddeployqt` settings file from CMake vars/target properties.
- **Important symbols/config:** Reads Android/Qt vars and many `QT_ANDROID_*` target properties; writes `QT_ANDROID_DEPLOYMENT_SETTINGS_FILE`.
- **Dependencies:** Target finalization timing, Android NDK/SDK vars, `qt_finalize_target()`.
- **Integration role:** Core transform layer from CMake model to Android deployment input.
- **Risks/study notes:** Deprecated since 6.5 (implicitly handled by newer flow); property changes must occur before finalization.

### `sources/desktop/qtbase/src/corelib/doc/src/cmake/qt_deploy_qt_conf.qdoc`
- **Purpose:** Deployment-script API to generate `qt.conf`.
- **Important symbols/config:** Absolute `file_path`; optional per-path overrides (`*_DIR`).
- **Dependencies:** Must run in deploy script context; often via higher-level deploy commands.
- **Integration role:** Controls runtime Qt path resolution in deployed layout.
- **Risks/study notes:** Wrong relative path mapping can break plugin/QML resolution.

### `sources/desktop/qtbase/src/corelib/doc/src/cmake/qt_deploy_runtime_dependencies.qdoc`
- **Purpose:** Deploy executable runtime deps (Qt libs/plugins and platform-specific extras).
- **Important symbols/config:** `EXECUTABLE` required; plugin include/exclude filters; `GENERATE_QT_CONF`; overwrite/app-store/compliance/runtime toggles; Linux regex/file filters.
- **Dependencies:** Deploy script phase only; uses `macdeployqt`/`windeployqt` on macOS/Windows and `file(GET_RUNTIME_DEPENDENCIES)` on Linux.
- **Integration role:** Central deploy primitive used by generated deploy scripts.
- **Risks/study notes:** Raw target names unsupported for path args; platform behavior differs significantly; plugin name vs target-name confusion is common.

### `sources/desktop/qtbase/src/corelib/doc/src/cmake/qt_deploy_translations.qdoc`
- **Purpose:** Deploy and merge needed Qt translation catalogs into `qt_<lang>.qm`.
- **Important symbols/config:** `LOCALES`, `CATALOGS`, `LCONVERT`, `VERBOSE`.
- **Dependencies:** Deploy-script phase; uses Qt `lconvert`.
- **Integration role:** i18n deployment complement to runtime dependency deployment.
- **Risks/study notes:** Omitted filters can deploy broad locale/catalog sets.

### `sources/desktop/qtbase/src/corelib/doc/src/cmake/qt_disable_unicode_defines.qdoc`
- **Purpose:** Prevent automatic `UNICODE`/`_UNICODE` compiler definitions on target.
- **Important symbols/config:** `qt_disable_unicode_defines(target)`.
- **Dependencies:** Interacts with Qt’s default target definitions behavior.
- **Integration role:** Compatibility control for projects expecting non-Qt5-style CMake behavior.
- **Risks/study notes:** Can expose Windows API text-macro mismatches in legacy code.

### `sources/desktop/qtbase/src/corelib/doc/src/cmake/qt_extract_metatypes.qdoc`
- **Purpose:** Collect metatype JSON for a target from AUTOMOC and/or manual moc JSON outputs.
- **Important symbols/config:** `MANUAL_MOC_JSON_FILES`, `OUTPUT_FILES`; auto-invocation behavior since 6.8.
- **Dependencies:** `moc --collect-json`, AUTOMOC pipeline, `qt_add_library`, `qt_add_qml_module`.
- **Integration role:** Metadata backbone for tooling/features needing metatype introspection (notably QML ecosystem paths).
- **Risks/study notes:** Manual JSON list maintenance is error-prone; finalization timing/automation differs by CMake version.

### `sources/desktop/qtbase/src/corelib/doc/src/cmake/qt_finalize_project.qdoc`
- **Purpose:** End-of-config project-level finalization (dependency walk/resolution/deploy prep).
- **Important symbols/config:** `qt_finalize_project()`.
- **Dependencies:** Needed explicitly on CMake < 3.19; tied to Android dependency collection variables.
- **Integration role:** Project-wide completion hook for deferred Qt processing.
- **Risks/study notes:** Missing manual call on older CMake can silently break Android deployment dependency capture.

### `sources/desktop/qtbase/src/corelib/doc/src/cmake/qt_finalize_target.qdoc`
- **Purpose:** Platform/type-specific post-creation target finalization.
- **Important symbols/config:** Handles Android deployment file/APK target creation, WASM shell artifacts, iOS fallback identifiers/team.
- **Dependencies:** Normally invoked by `qt_add_executable/library/plugin`; affected by disable vars for iOS fallback fields.
- **Integration role:** Core execution point where many Qt target properties take effect.
- **Risks/study notes:** Must run in same directory scope; timing/deferral governs whether later property changes are respected.

### `sources/desktop/qtbase/src/corelib/doc/src/cmake/qt_generate_deploy_app_script.qdoc`
- **Purpose:** Generate install-time deploy script for app dependency deployment.
- **Important symbols/config:** `TARGET`, `OUTPUT_SCRIPT`, plugin filters, translations/compiler-runtime toggles, deploy-tool and dependency filter options.
- **Dependencies:** Supported for host=target on Windows/macOS/Linux; emits script calling `qt_deploy_runtime_dependencies()`.
- **Integration role:** High-level convenience wrapper for standard deployment layout.
- **Risks/study notes:** Unsupported cross-host scenarios unless suppressed; assumes recommended install structure.

### `sources/desktop/qtbase/src/corelib/doc/src/cmake/qt_generate_deploy_script.qdoc`
- **Purpose:** Generate custom deployment script content with Qt deploy APIs pre-wired.
- **Important symbols/config:** `OUTPUT_SCRIPT`, optional `TARGET`, `NAME`, `CONTENT`.
- **Dependencies:** `install(SCRIPT ...)`; multi-config naming support.
- **Integration role:** Flexible low-level entry for custom deploy workflows.
- **Risks/study notes:** Caller owns correctness of embedded script logic.

### `sources/desktop/qtbase/src/corelib/doc/src/cmake/qt_generate_moc.qdoc`
- **Purpose:** Low-level one-off moc invocation rule generation.
- **Important symbols/config:** `qt_generate_moc(src_file dest_file [TARGET target])`.
- **Dependencies:** `moc`; optional target include/defines propagation.
- **Integration role:** Escape hatch when AUTOMOC or wrappers are insufficient.
- **Risks/study notes:** Manual moc orchestration is brittle; prefer AUTOMOC where possible.

### `sources/desktop/qtbase/src/corelib/doc/src/cmake/qt_import_plugins.qdoc`
- **Purpose:** Fine-grained plugin include/exclude control for static import and dynamic deployment.
- **Important symbols/config:** `INCLUDE/EXCLUDE`, `INCLUDE_BY_TYPE/EXCLUDE_BY_TYPE`, `NO_DEFAULT`.
- **Dependencies:** Target-linked Qt modules, plugin metadata/types, Android deploy packaging behavior.
- **Integration role:** Policy surface for plugin footprint minimization and static plugin composition.
- **Risks/study notes:** Plugin names/types must be correct; static/dynamic implications differ.

### `sources/desktop/qtbase/src/corelib/doc/src/cmake/qt_policy.qdoc`
- **Purpose:** Set/get Qt CMake policy behaviors (`QTPxxxx`).
- **Important symbols/config:** `qt_policy(SET ... OLD|NEW)`, `qt_policy(GET ... var)`, `QT_KNOWN_POLICY_<name>`.
- **Dependencies:** Policy catalog and versioned behavior changes in Qt CMake API.
- **Integration role:** Compatibility/version-migration control mechanism.
- **Risks/study notes:** Invalid policy names error out; mixed-version projects should guard policy existence.

### `sources/desktop/qtbase/src/corelib/doc/src/cmake/qt_set_finalizer_mode.qdoc`
- **Purpose:** Enable/disable specific target finalization modes pre-finalization.
- **Important symbols/config:** `ENABLE|DISABLE MODES ...`; currently documented mode: `static_plugins`.
- **Dependencies:** Finalization lifecycle (`qt_finalize_target()`), static Qt builds.
- **Integration role:** Specialized tuning knob for static plugin initialization linkage strategy.
- **Risks/study notes:** Must be called before finalization; limited mode surface.

### `sources/desktop/qtbase/src/corelib/doc/src/cmake/qt_standard_project_setup.qdoc`
- **Purpose:** Apply standard project-wide Qt/CMake defaults and policy setup.
- **Important symbols/config:** `REQUIRES`, `SUPPORTS_UP_TO`, `I18N_TRANSLATED_LANGUAGES`, `I18N_SOURCE_LANGUAGE`; sets `CMAKE_AUTOMOC/AUTOUIC`, `GNUInstallDirs`, folder defaults, RPATH augmentation.
- **Dependencies:** Early placement after `find_package(Qt6 ...)`; interacts with Qt policy system and install layout variables.
- **Integration role:** Canonical baseline initializer for modern Qt CMake projects.
- **Risks/study notes:** Calling late yields partial/uneven effect; can be globally suppressed by `QT_NO_STANDARD_PROJECT_SETUP`.

### `sources/desktop/qtbase/src/corelib/doc/src/cmake/qt_wrap_cpp.qdoc`
- **Purpose:** Low-level macro to create moc rules/files from sources/headers.
- **Important symbols/config:** New target-based signature (since 6.8) preferred; legacy var-based signature retained; `OPTIONS`, `DEPENDS`, optional `TARGET`.
- **Dependencies:** `moc`, target compile defs/includes, directory-scope relation to target.
- **Integration role:** Manual moc wiring when AUTOMOC is unsuitable.
- **Risks/study notes:** Generator-expression escaping in `OPTIONS` is fragile; wrong signature/target context can produce incorrect include paths.

