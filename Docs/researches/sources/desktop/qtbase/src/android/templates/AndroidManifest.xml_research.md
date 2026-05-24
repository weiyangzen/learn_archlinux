# Research: sources/desktop/qtbase/src/android/templates/AndroidManifest.xml

Source group: `group-014120-f9bddf6b05a4`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/desktop/qtbase/src/android/templates/.gitignore`
- **Purpose**: Ignore Android/IDE/build-local artifacts in generated or copied Qt Android template projects.
- **Important entries**:
  - IDE/editor state: `.idea/`, `.qtcreator/`, `.zed/`, `.settings/`, `.project`, `*.iml`, `*.swp`.
  - Build outputs: `.gradle/`, `.cxx`, `.externalNativeBuild`, `build/`, `captures/`.
  - Machine-local config: `local.properties`.
  - User-local Qt/CMake files: `*.pro.user*`, `CMakeLists.txt.user*`.
- **Dependencies**: Implicitly tied to Gradle, Android NDK/CMake, and common IDEs.
- **Integration role**: Keeps template consumers from committing ephemeral files; supports clean source control hygiene for Android Qt app scaffolds.
- **Risks**: If teams rely on tracked `local.properties`-style overrides (not recommended), this ignore list will hide them.
- **Study notes**: This file indicates template consumers are expected to build with Gradle + Android tooling and may use multiple IDEs.

---

### `sources/desktop/qtbase/src/android/templates/AndroidManifest.xml`
- **Purpose**: Base Android manifest template for Qt Android apps/libraries, with token placeholders replaced during deployment.
- **Important symbols/configuration**:
  - Placeholder tokens: `%%INSERT_VERSION_CODE%%`, `%%INSERT_VERSION_NAME%%`, `%%INSERT_APP_NAME%%`, `%%INSERT_APP_ICON%%`, `%%INSERT_APP_LIB_NAME%%`, `%%INSERT_APP_ARGUMENTS%%`, plus permission/feature insertion markers.
  - Qt runtime binding:
    - `application` class: `org.qtproject.qt.android.bindings.QtApplication`
    - `activity` class: `org.qtproject.qt.android.bindings.QtActivity`
  - Main launch setup: `MAIN` + `LAUNCHER` intent filter.
  - `android.app.lib_name` metadata links manifest to native Qt library.
  - File sharing: `androidx.core.content.FileProvider` with `@xml/qtprovider_paths`.
  - Back navigation: `android:enableOnBackInvokedCallback="true"` (modern back callback path).
- **Dependencies**:
  - Qt Android Java bindings package.
  - AndroidX Core (`FileProvider`).
  - Resource file `res/xml/qtprovider_paths` (must exist in final project/resources set).
- **Integration role**: Central contract between Android app lifecycle and Qt native runtime bootstrap.
- **Risks**:
  - Unreplaced placeholders break build/package.
  - `android:exported="true"` on launcher activity is required on modern Android, but any extra exported components must be reviewed carefully.
  - Broad `configChanges` shifts lifecycle handling to app/Qt layer; regressions possible on uncommon config transitions.
- **Study notes**: This is template-first, deployment-tool-driven; correctness depends on token substitution and matching Gradle properties/resources.

---

### `sources/desktop/qtbase/src/android/templates/CMakeLists.txt`
- **Purpose**: Registers and installs/copies Android template assets as part of QtBase build/install flow.
- **Important symbols/configuration**:
  - `template_files`: `.gitignore`, `AndroidManifest.xml`, `build.gradle`, `settings.gradle`.
  - `template_directories`: `res`.
  - Target: `Qt${QtBase_VERSION_MAJOR}AndroidTemplates` with template sources.
  - Destination: `${QT_INSTALL_DIR}/${INSTALL_DATADIR}/src/android/templates`.
  - Uses `qt_copy_or_install(...)` for install/copy behavior.
  - Non-install builds: `qt_internal_copy_at_build_time(...)` gated by `if(NOT QT_WILL_INSTALL)`.
- **Dependencies**:
  - Qt internal CMake macros/functions (`qt_path_join`, `qt_copy_or_install`, `qt_internal_copy_at_build_time`).
  - `QtBase_VERSION_MAJOR` and install dir variables from broader Qt build system.
- **Integration role**: Ensures template payload is available both in installed Qt SDKs and build trees.
- **Risks**:
  - Missing file/directory updates in `template_files`/`template_directories` can silently omit needed template assets.
  - Coupling to internal Qt CMake API means refactors there can break template deployment.
- **Study notes**: This file is packaging/infrastructure glue, not runtime logic.

---

### `sources/desktop/qtbase/src/android/templates/build.gradle`
- **Purpose**: Canonical Gradle build template used by Qt Android deployment tooling.
- **Important symbols/configuration**:
  - Buildscript deps:
    - AGP: `com.android.tools.build:gradle:9.0.0`
    - Kotlin plugin: `org.jetbrains.kotlin:kotlin-gradle-plugin:2.3.0`
  - Plugin indirection: `apply plugin: qtGradlePluginType` (app vs library selected externally).
  - AndroidX runtime dep: `androidx.core:core:1.17.0`.
  - Tooling vars expected from `gradle.properties` (managed by QtCreator/androiddeployqt):
    - `androidBuildToolsVersion`, `androidCompileSdkVersion`, `androidNdkVersion`,
      `qtAndroidDir`, `qtGradlePluginType`, plus SDK/ABI values.
  - Namespace/package: `namespace = androidPackageName`.
  - Source set merges Qt-provided Android sources/resources with project-local dirs.
  - Java 17 compatibility and `-Xlint:all` for Java compile tasks.
  - AAPT no-compress for `rcc` Qt resource bundles.
  - `packagingOptions.jniLibs.useLegacyPackaging = legacyPackaging`.
  - ABI filters from `qtTargetAbiList`.
- **Dependencies**:
  - Google + Maven Central repos.
  - Qt-generated `gradle.properties` values.
  - Qt Android directory layout (`qtAndroidDir/src`, `qtAndroidDir/res`).
- **Integration role**: Bridge between Qt deployment metadata and Android Gradle build pipeline.
- **Risks**:
  - Manual edits to managed Gradle properties can break deployment/build consistency.
  - Version coupling (AGP/Kotlin/Java/NDK) can cause incompatibilities if surrounding toolchain lags.
  - `legacyPackaging` behavior affects native library packaging/runtime loading on different Android versions.
- **Study notes**: Most project identity/toolchain knobs are externalized; this template is intended to be stable and tool-updated rather than hand-maintained.

---

### `sources/desktop/qtbase/src/android/templates/settings.gradle`
- **Purpose**: Minimal settings file to bound Gradle root project scope.
- **Important symbols/configuration**: Comment-only placeholder; no explicit project includes/settings.
- **Dependencies**: Implicit Gradle default behavior.
- **Integration role**: Ensures template includes a valid `settings.gradle` artifact even when no multi-module config is needed.
- **Risks**: If future template needs module includes/plugin management, this stub must be expanded.
- **Study notes**: Presence is structural; functionality is intentionally minimal.

