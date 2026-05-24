# Research: sources/desktop/qtbase/src/network/android/jar/gradle.properties

Source group: `group-014452-ffcbcbf02cb4`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/desktop/qtbase/src/network/android/jar/.gitignore`
- **Purpose**: Prevents checked-in Gradle wrapper/scripts for this module because build tooling is expected to come from Qt/CMake templates.
- **Important symbols/config**:
  - Ignores `gradle/wrapper/`, `gradlew`, `gradlew.bat`.
- **Dependencies**: Implicit dependency on external/template-provided Gradle launcher and wrapper artifacts.
- **Integration role**: Keeps this submodule lightweight and aligned with Qt’s centralized Android build flow.
- **Risks**:
  - Standalone local Gradle invocation may fail if template-generated wrapper/scripts are missing.
  - Contributors may assume wrapper exists and hit onboarding friction.
- **Study notes**:
  - Confirm where Qt generates/provides wrapper scripts in the super-build.
  - Check whether CI always drives this via CMake (not direct Gradle).

### `sources/desktop/qtbase/src/network/android/jar/CMakeLists.txt`
- **Purpose**: Defines how Qt builds and installs the Android network Java jar from CMake.
- **Important symbols/config**:
  - `java_sources`: `QtNetwork.java`.
  - `qt_internal_add_jar(Qt${QtBase_VERSION_MAJOR}AndroidNetwork ...)`: creates versioned jar target.
  - `OUTPUT_DIR "${QT_BUILD_DIR}/jar"`: centralized jar output location.
  - `install_jar(... DESTINATION ${INSTALL_DATADIR}/jar COMPONENT Devel)`: installs into data `jar` path under `Devel` component.
- **Dependencies**:
  - Qt internal CMake APIs: `qt_internal_add_jar`, `qt_path_join`, `install_jar`.
  - `QtBase_VERSION_MAJOR`, `QT_BUILD_DIR`, `INSTALL_DATADIR` variables from broader Qt build system.
- **Integration role**: Bridges Java Android network helper code into QtBase build/install artifacts so native Qt Android deployment can bundle/use it.
- **Risks**:
  - Reliance on internal Qt CMake functions may complicate external reuse.
  - Versioned target naming ties packaging to Qt major version expectations.
- **Study notes**:
  - Trace consumers of `Qt*AndroidNetwork` jar in Android deployment steps.
  - Verify `COMPONENT Devel` is intentional for runtime packaging paths.

### `sources/desktop/qtbase/src/network/android/jar/build.gradle`
- **Purpose**: Gradle-side Android library module config for compiling Java sources used in Qt Android network jar.
- **Important symbols/config**:
  - Plugin alias: `libs.plugins.android.library` (version-catalog driven).
  - `namespace = 'org.qtproject.qt.android.network'`.
  - `compileSdk` default `36`, overridable via `compileSdk` project property.
  - `minSdk` default `28`, overridable via `minSdk` property.
  - `sourceSets.main.java.srcDirs = ['src']`.
- **Dependencies**:
  - Android Gradle Plugin via version catalog alias.
  - `libs` catalog definition (not shown here).
- **Integration role**: Provides Android-specific compilation metadata likely invoked through Qt’s generated Gradle project/templates when building the jar.
- **Risks**:
  - Default SDK levels can drift against Qt’s documented Android support matrix.
  - Missing/incorrect `libs` catalog setup will break plugin alias resolution.
- **Study notes**:
  - Locate version-catalog definition (`libs.versions.toml`) used by template flow.
  - Check if Java/Kotlin compatibility levels are inherited elsewhere.

### `sources/desktop/qtbase/src/network/android/jar/gradle.properties`
- **Purpose**: Project-level Gradle performance/runtime and AndroidX behavior settings.
- **Important symbols/config**:
  - `org.gradle.jvmargs=-Xmx3200m ... -Dfile.encoding=UTF-8`.
  - `org.gradle.parallel=true`.
  - `android.useAndroidX=true`.
  - `org.gradle.configuration-cache=true`.
- **Dependencies**:
  - Depends on Gradle/AGP compatibility with configuration cache and parallel execution.
- **Integration role**: Tunes build reliability/performance for this Android jar module in Qt’s build pipeline.
- **Risks**:
  - `configuration-cache` can expose plugin/task incompatibilities.
  - Aggressive JVM memory defaults may be high for constrained builder environments.
- **Study notes**:
  - Validate configuration-cache support for the exact AGP/Gradle versions in Qt templates.
  - Confirm whether CI uses these properties directly or overrides them globally.

### `sources/desktop/qtbase/src/network/android/jar/settings.gradle`
- **Purpose**: Defines plugin/dependency repository policy and project identity.
- **Important symbols/config**:
  - `pluginManagement.repositories`: `google()`, `mavenCentral()`, `gradlePluginPortal()`.
  - `dependencyResolutionManagement.repositoriesMode = FAIL_ON_PROJECT_REPOS`.
  - Dependency repos restricted to `google()` and `mavenCentral()`.
  - `rootProject.name = 'Qt6AndroidNetwork'`.
- **Dependencies**:
  - Internet/package access to Google Maven, Maven Central, Gradle Plugin Portal.
- **Integration role**: Enforces deterministic repository sourcing and names the Gradle root project for this module.
- **Risks**:
  - Strict `FAIL_ON_PROJECT_REPOS` can break if subprojects/plugins require custom repos.
  - Network/repository outages directly impact builds.
- **Study notes**:
  - Check whether Qt mirrors/caches these repositories in CI.
  - Confirm project name aligns with artifact naming conventions used downstream.

