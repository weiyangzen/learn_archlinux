# Research: sources/desktop/qtbase/tests/auto/corelib/platform/android_legacy_packaging/testdata/build.gradle

Source group: `group-015322-c9882a43f4ea`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/desktop/qtbase/tests/auto/corelib/platform/android_legacy_packaging/testdata/build.gradle`

### Purpose
Gradle testdata build script for a Qt-on-Android scenario that explicitly enables **legacy native library packaging** (`packagingOptions.jniLibs.useLegacyPackaging true`). It appears designed to validate Android packaging behavior in Qt’s `android_legacy_packaging` test area.

### Important symbols / configuration
- `classpath 'com.android.tools.build:gradle:9.0.0'`: pins Android Gradle Plugin version.
- `apply plugin: qtGradlePluginType`: plugin type injected externally (app vs library).
- External variables expected from `gradle.properties` (per inline comment):
  - `androidBuildToolsVersion`
  - `androidCompileSdkVersion`
  - `androidNdkVersion`
  - `qtAndroidDir`
  - `qtGradlePluginType`
  - `androidPackageName`
  - `qtMinSdkVersion`, `qtTargetSdkVersion`, `qtTargetAbiList`
- `namespace = androidPackageName`: namespace is externalized.
- `packagingOptions.jniLibs.useLegacyPackaging true`: forces extraction-style JNI packaging behavior.
- `sourceSets.main`: mixes Qt Android sources/resources (`qtAndroidDir`) with local test dirs.
- Java toolchain compatibility set to `JavaVersion.VERSION_17`.
- `aaptOptions.noCompress 'rcc'`: preserves Qt resource container files.
- `defaultConfig.ndk.abiFilters = qtTargetAbiList.split(",")`: ABI control via external list.

### Dependencies
- Repositories: `google()`, `mavenCentral()`.
- Runtime:
  - Local `libs/*.jar`, `libs/*.aar`
  - `androidx.core:core:1.17.0`
- Build dependency: Android Gradle Plugin `9.0.0`.

### Integration role
Acts as fixture input for Qt’s automated Android packaging tests. It mirrors `androiddeployqt`/Qt Creator-generated project structure and validates that injected Qt/Android build properties produce expected packaging outcomes under legacy JNI handling.

### Risks / fragility
- Highly dependent on externally injected Gradle properties; missing/malformed values will break configuration.
- AGP version is hard-pinned; behavior may drift with Gradle/AGP ecosystem changes.
- `qtTargetAbiList.split(",")` assumes clean comma-separated formatting (whitespace or empty items could cause issues).
- Legacy JNI packaging is intentionally non-default behavior; may diverge from modern Android packaging expectations.

### Study notes
- This file is best read as **test fixture configuration**, not general app-template guidance.
- Key assertion surface for this test data is likely the effect of `useLegacyPackaging true` combined with Qt-provided JNI libs in `libs/`.
- The inline comment is authoritative on ownership of version/config variables: tools update `gradle.properties`, manual edits are discouraged.

