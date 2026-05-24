# Research: sources/desktop/qtbase/src/android/templates_cmake/gradle/libs.versions.toml

Source group: `group-014127-19707b7a05c1`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/desktop/qtbase/src/android/templates_cmake/gradle/libs.versions.toml`

### Purpose
Central Gradle Version Catalog for Qt’s Android CMake template. It pins plugin and library versions used by generated Gradle projects, improving consistency and easier upgrades.

### Important symbols / configuration
- `[versions]`
  - `agp = "9.0.0"`: Android Gradle Plugin version shared by app and dynamic-feature plugins.
  - `kotlin = "2.3.0"`: Kotlin Android plugin version.
  - `play-feature-delivery = "2.1.0"`: Google Play dynamic feature delivery library.
  - `androidx-core = "1.17.0"`: AndroidX Core runtime dependency.
- `[libraries]`
  - `androidx-core` maps to `androidx.core:core` using `version.ref = "androidx-core"`.
  - `play-feature-delivery` maps to `com.google.android.play:feature-delivery` using version ref.
- `[plugins]`
  - `android-application` -> `com.android.application` (`agp`).
  - `android-dynamic-feature` -> `com.android.dynamic-feature` (`agp`).
  - `kotlin-android` -> `org.jetbrains.kotlin.android` (`kotlin`).

### Dependencies
- Build plugins: Android Gradle Plugin, Kotlin Android plugin.
- Runtime/build libraries: AndroidX Core, Play Feature Delivery.
- Indirectly depends on Gradle version compatibility with AGP 9.0.0 and Kotlin 2.3.0.

### Integration role
Used by Gradle template(s) under Qt Android CMake scaffolding to resolve plugin aliases and library coordinates. Enables shared dependency definitions across generated Android app + dynamic-feature modules.

### Risks
- Version skew risk: AGP 9.0.0 may require specific Gradle/JDK levels; mismatch can break template builds.
- Kotlin/AGP compatibility coupling: Kotlin 2.3.0 must remain compatible with selected AGP.
- Dynamic feature dependency (`play-feature-delivery`) introduces Play-specific behavior; non-Play distribution paths may not need it.
- Centralized catalog means one bad bump affects all template consumers.

### Study notes
- Confirm where aliases are consumed (`plugins { alias(...) }`, `dependencies { implementation(libs...) }`) in adjacent template build files.
- Track Qt’s supported Android toolchain matrix (Gradle/JDK/SDK/NDK) before updating versions.
- For future upgrades, validate app + dynamic-feature module sync together since both share `agp`.

