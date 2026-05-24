# Research: sources/desktop/qtbase/src/android/jar/gradle.properties

Source group: `group-014091-eaf1529e1fdd`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/desktop/qtbase/src/android/jar/.gitignore`

- **Purpose**: Keeps generated/templated Gradle wrapper artifacts out of version control in this Qt Android jar subtree.
- **Important configuration**:
  - Ignores `gradle/wrapper/`, `gradlew`, `gradlew.bat`.
  - Comment states wrappers/scripts come from templates and are invoked via CMake flow.
- **Dependencies**: Assumes external/template-provided Gradle wrapper exists during build steps.
- **Integration role**: Prevents local/generated wrapper drift from polluting repository history.
- **Risks**:
  - If template/wrapper provisioning fails, missing committed wrapper files can block local standalone Gradle use.
- **Study notes**:
  - Cross-check where wrapper/template files are injected in Qt’s Android build pipeline (likely CMake-side tooling).

## `sources/desktop/qtbase/src/android/jar/CMakeLists.txt`

- **Purpose**: Defines and installs the Qt Android Java jar from source files as part of QtBase build.
- **Important symbols/configuration**:
  - `set(java_sources ...)`: explicit list of Java classes under `org.qtproject.qt.android` and `extras`.
  - `qt_internal_add_jar(Qt${QtBase_VERSION_MAJOR}Android ...)`: creates versioned jar target (e.g., Qt6Android).
  - `OUTPUT_DIR "${QT_BUILD_DIR}/jar"`: build artifact location.
  - `qt_path_join(destination ${INSTALL_DATADIR} "jar")` + `install_jar(... COMPONENT Devel)`: install path/component wiring.
- **Dependencies**:
  - Qt internal CMake functions/macros (`qt_internal_add_jar`, `install_jar`, `qt_path_join`).
  - Java source tree consistency; QtBase version variable.
- **Integration role**:
  - Bridge between Java Android glue layer and Qt CMake build/install system.
  - Publishes jar for downstream Android packaging/runtime integration.
- **Risks**:
  - Manual source list can go stale (new file not built, removed file still referenced).
  - Versioned target naming means consumers must resolve correct major-version jar name.
- **Study notes**:
  - Track coupling between listed Java classes and native JNI entry points.
  - Compare this list with runtime-required classes to detect omission risk.

## `sources/desktop/qtbase/src/android/jar/build.gradle`

- **Purpose**: Minimal Gradle Android library module definition for compiling the Java sources.
- **Important symbols/configuration**:
  - `plugins { alias(libs.plugins.android.library) }`: uses version-catalog plugin alias.
  - `group = 'org.qtproject.qt'`.
  - `android.namespace = 'org.qtproject.qt.android'`.
  - `compileSdk` from project property fallback `'36'`.
  - `defaultConfig.minSdk` from project property fallback `'28'`.
  - `sourceSets.main.java.srcDirs = ['src']`.
- **Dependencies**:
  - Android Gradle Plugin via `libs.plugins.android.library`.
  - Version catalog (`libs`) and optional Gradle properties (`compileSdk`, `minSdk`).
- **Integration role**:
  - Provides Gradle-side build metadata aligned to the same source tree CMake packages.
- **Risks**:
  - Fallback SDK levels may diverge from broader Qt Android support matrix if not centrally synchronized.
  - Reliance on version catalog alias means build fails if catalog not wired in template context.
- **Study notes**:
  - Verify where `libs.versions.toml` comes from in this project/template chain.
  - Check if `minSdk=28` is policy or temporary floor for Qt Android module.

## `sources/desktop/qtbase/src/android/jar/gradle.properties`

- **Purpose**: Project-level Gradle runtime/performance and AndroidX toggles.
- **Important symbols/configuration**:
  - JVM args: `-Xmx3200m`, metaspace cap, OOM heap dump, UTF-8.
  - `org.gradle.parallel=true`.
  - `android.useAndroidX=true`.
  - `org.gradle.configuration-cache=true`.
- **Dependencies**:
  - Gradle daemon behavior and AGP compatibility with configuration cache.
- **Integration role**:
  - Stabilizes and speeds Gradle invocations used in Qt Android jar build path.
- **Risks**:
  - Configuration cache can expose plugin/task incompatibilities.
  - Fixed memory settings may be too high/low depending on CI/host constraints.
- **Study notes**:
  - Validate configuration-cache compatibility in all invoked tasks.
  - Confirm CI environments tolerate 3.2GB heap reservation.

## `sources/desktop/qtbase/src/android/jar/settings.gradle`

- **Purpose**: Central Gradle settings for plugin and dependency repository resolution.
- **Important symbols/configuration**:
  - `pluginManagement.repositories`: `google()`, `mavenCentral()`, `gradlePluginPortal()`.
  - `dependencyResolutionManagement.repositoriesMode = FAIL_ON_PROJECT_REPOS`.
  - Dependency repos limited to `google()` and `mavenCentral()`.
  - `rootProject.name = 'Qt6Android'`.
- **Dependencies**:
  - External artifact availability in Google/Maven Central/Plugin Portal.
- **Integration role**:
  - Enforces reproducible repository policy and defines project identity for the Gradle module used by Qt Android jar tooling.
- **Risks**:
  - `FAIL_ON_PROJECT_REPOS` is strict; any transitive need for custom repos will fail fast.
  - Root project name is static (`Qt6Android`) while CMake target is version-variable; naming mismatch could confuse diagnostics, though not necessarily functional.
- **Study notes**:
  - Check whether template-generated multi-module builds rely on this strict repo mode.
  - Confirm project name expectations in CI logs/tooling.

