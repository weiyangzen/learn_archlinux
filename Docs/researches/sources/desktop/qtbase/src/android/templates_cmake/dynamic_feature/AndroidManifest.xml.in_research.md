# Research: sources/desktop/qtbase/src/android/templates_cmake/dynamic_feature/AndroidManifest.xml.in

Source group: `group-014126-d2723b79309c`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/desktop/qtbase/src/android/templates_cmake/dynamic_feature/AndroidManifest.xml.in`
- **Purpose:** Template manifest for an Android Dynamic Feature module in Qt’s CMake Android pipeline.
- **Important symbols/configuration:**  
  - `dist:module` declares feature metadata.  
  - `dist:instant="true"` marks the feature as instant-capable.  
  - `dist:title="${featureTitle}"` uses a manifest placeholder injected from Gradle.  
  - `dist:on-demand` configures Play Feature Delivery as on-demand install.  
  - `dist:fusing dist:include="false"` excludes feature from fused/universal distribution paths.  
  - `<application android:hasCode="false"/>` declares no app code in this module.
- **Dependencies:** Android manifest distribution namespace (`xmlns:dist`) and Play Feature Delivery semantics; placeholder value must be provided by Gradle (`featureTitle`).
- **Integration role:** Sits as the module-level manifest paired with the dynamic feature Gradle template; consumed after placeholder substitution during Qt Android packaging.
- **Risks:**  
  - `hasCode="false"` conflicts if code/assets requiring code hooks are later added.  
  - `instant=true` + `on-demand` + `fusing=false` can be distribution-policy sensitive and must align with Play setup and base module config.
- **Study notes:** Verify how `${featureTitle}` is resolved and how this manifest is merged with base app manifest in the generated project.

### `sources/desktop/qtbase/src/android/templates_cmake/dynamic_feature/build.gradle.in`
- **Purpose:** Gradle build script template for Qt-generated Android Dynamic Feature modules (CMake flow).
- **Important symbols/configuration:**  
  - `alias(libs.plugins.android.dynamic.feature)` uses version-catalog plugin aliasing.  
  - `@GRADLE_DEPENDENCIES@`, `@SOURCE_SETS@`, `@DEFAULT_CONFIG_VALUES@`, `@ANDROID_DEPLOYMENT_EXTRAS@` are template injection points.  
  - `namespace = '@PACKAGE_NAME@'`, `compileSdk`/`buildToolsVersion`/`ndkVersion` come from Qt tooling-substituted values.  
  - `manifestPlaceholders.featureTitle = "@string/${project.name}_title"` feeds the manifest `${featureTitle}`.  
  - `JavaCompile` adds `-Xlint:all`; `compileOptions` pins Java 17.  
  - `androidResources.noCompress += ['rcc']` preserves Qt resource container files.
- **Dependencies:**  
  - Android Gradle Plugin dynamic-feature support and Gradle version-catalog setup (`libs`).  
  - Injected dependency block likely ties feature to base module and Qt runtime artifacts.  
  - NDK/toolchain versions must match Qt Android toolchain expectations.
- **Integration role:** Primary build-definition template for generated dynamic feature module; coordinates SDK/NDK levels, source layout, manifest placeholder wiring, and Qt-specific resource handling.
- **Risks:**  
  - Placeholder substitution failures will produce invalid Gradle scripts or missing manifest values.  
  - Java 17 requirement may fail on older AGP/JDK environments.  
  - Incorrect SDK/NDK/build-tools values can break native builds.  
  - Removing `noCompress 'rcc'` may break or degrade Qt resource loading.
- **Study notes:** Trace where each `@...@` token is populated in Qt’s Android deployment/CMake scripts to understand environment-driven behavior and module customization boundaries.

