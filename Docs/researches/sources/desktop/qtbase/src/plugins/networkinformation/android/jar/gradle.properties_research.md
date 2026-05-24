# Research: sources/desktop/qtbase/src/plugins/networkinformation/android/jar/gradle.properties

Source group: `group-014537-e2867d6d0a9d`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/desktop/qtbase/src/plugins/networkinformation/android/jar/.gitignore`

**Purpose**
- Keeps generated/local Gradle launcher artifacts out of VCS for this Android JAR subproject.

**Important symbols / configuration**
- Ignores `gradle/wrapper/`, `gradlew`, `gradlew.bat`.
- Comment states wrappers/scripts come from templates invoked by CMake, not stored here.

**Dependencies**
- Implicit dependency on CMake/template machinery to provide Gradle wrapper/scripts at build time.

**Integration role**
- Enforces repository policy: this module is CMake-driven and should not own wrapper binaries/scripts directly.

**Risks**
- Reproducibility risk if template-provided wrapper version differs across environments.
- Contributor friction if local Gradle scripts are expected but not generated.

**Study notes**
- Verify where CMake generates/fetches wrapper content and how version pinning is controlled.

---

## `sources/desktop/qtbase/src/plugins/networkinformation/android/jar/build.gradle`

**Purpose**
- Defines an Android library module build for Qt’s Android network information backend JAR.

**Important symbols / configuration**
- Plugin: `alias(libs.plugins.android.library)` (version-catalog based).
- `namespace = 'org.qtproject.qt.android.networkinformation'`.
- `compileSdk` from project property `compileSdk`, fallback `36`.
- `minSdk` from property `minSdk`, fallback `28`.
- `sourceSets.main.java.srcDirs = ['src']` (non-default Java source directory).

**Dependencies**
- Android Gradle Plugin via version catalog (`libs`).
- Project properties (`compileSdk`, `minSdk`) optionally injected by outer build.
- Standard Android/Gradle toolchain.

**Integration role**
- Provides the Android-side library artifact/config that CMake/Qt build orchestration can consume.
- Property fallbacks allow standalone or orchestrated builds with external overrides.

**Risks**
- If `libs.plugins.android.library` alias is missing/misaligned, build fails early.
- API compatibility constraints from `minSdk 28` and chosen `compileSdk`.
- Custom `src` layout can break if source files are placed in default `src/main/java`.

**Study notes**
- Inspect version catalog (`libs.versions.toml`) and CMake glue that passes SDK properties.
- Confirm whether any Kotlin/resources are expected; only Java source dir is explicitly configured.

---

## `sources/desktop/qtbase/src/plugins/networkinformation/android/jar/gradle.properties`

**Purpose**
- Sets Gradle daemon/performance and AndroidX behavior for this module/build context.

**Important symbols / configuration**
- `org.gradle.jvmargs=-Xmx3200m -XX:MaxMetaspaceSize=768m ... -Dfile.encoding=UTF-8`.
- `org.gradle.parallel=true`.
- `android.useAndroidX=true`.
- `org.gradle.configuration-cache=true`.

**Dependencies**
- Depends on Gradle/AGP support for parallelism and configuration cache compatibility.
- AndroidX-enabled dependency ecosystem if Android APIs/libraries require it.

**Integration role**
- Improves build throughput and standardizes runtime encoding/memory behavior in automated Qt build flows.

**Risks**
- Configuration cache can surface plugin/task incompatibilities.
- High JVM memory settings may be unsuitable on constrained CI machines.
- Parallel builds can expose hidden task ordering issues.

**Study notes**
- Validate cache hit rate and incompatibility warnings in CI logs.
- Check whether module tasks are fully configuration-cache safe.

---

## `sources/desktop/qtbase/src/plugins/networkinformation/android/jar/settings.gradle`

**Purpose**
- Configures plugin and dependency repository resolution and declares the Gradle root project identity.

**Important symbols / configuration**
- `pluginManagement.repositories`: `google()`, `mavenCentral()`, `gradlePluginPortal()`.
- `dependencyResolutionManagement.repositoriesMode = FAIL_ON_PROJECT_REPOS`.
- Dependency repositories limited to `google()` and `mavenCentral()`.
- `rootProject.name = 'Qt6AndroidNetworkInformationBackend'`.

**Dependencies**
- External artifact resolution relies on Google Maven, Maven Central, and Gradle Plugin Portal.

**Integration role**
- Enforces centralized, deterministic repository policy for this Android sub-build.
- Project naming clarifies artifact/build identity within larger Qt tooling.

**Risks**
- `FAIL_ON_PROJECT_REPOS` will hard-fail if downstream scripts/plugins attempt ad-hoc repos.
- Corporate/offline environments need mirrors for these repos or builds fail.

**Study notes**
- Confirm whether Qt/CMake generation ever injects additional repos; this setting forbids that.
- Review lockfile/version-catalog strategy (not shown here) for stronger reproducibility.

