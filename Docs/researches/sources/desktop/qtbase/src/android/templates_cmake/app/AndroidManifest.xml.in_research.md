# Research: sources/desktop/qtbase/src/android/templates_cmake/app/AndroidManifest.xml.in

Source group: `group-014125-8b98194676bc`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/desktop/qtbase/src/android/templates_cmake/app/AndroidManifest.xml.in`

**Purpose**
- Template Android manifest for Qt CMake Android apps; placeholders (`@...@`, `${...}`) are substituted during build/deploy.
- Declares app-level Android capabilities, entry activity, and Qt runtime hooks.

**Important symbols / configuration**
- Template injection points: `@APP_PERMISSIONS@`, `@APP_FEATURES@`, `@APP_ICON@`.
- Qt app/runtime bindings:
  - `application` name: `org.qtproject.qt.android.bindings.QtApplication`
  - main `activity`: `org.qtproject.qt.android.bindings.QtActivity`
- Activity metadata:
  - `android.app.lib_name` = `${appLibName}` (native lib to load)
  - `android.app.arguments` = `${appArguments}`
- Compatibility and behavior:
  - extensive `configChanges` list (Qt handles many runtime config changes itself)
  - `launchMode="singleTop"`, exported launcher activity
  - `android:enableOnBackInvokedCallback="true"`
- File sharing provider:
  - `androidx.core.content.FileProvider`
  - authority `${applicationId}.qtprovider`
  - path resource `@xml/qtprovider_paths`

**Dependencies**
- Android framework manifest schema + distribution namespace (`dist:`).
- Qt Android bindings package (`org.qtproject.qt.android.bindings.*`).
- AndroidX Core `FileProvider` and matching XML resource.

**Integration role**
- Works with `build.gradle.in` placeholders (`manifestPlaceholders`) for `appName`, `appLibName`, `appArguments`.
- Central contract between Qt deployment tooling and Android packaging/runtime startup.

**Risks**
- Placeholder substitution errors can break startup (`lib_name` mismatch) or manifest validity.
- `exported="true"` on launcher activity is required for modern Android but increases exposure if filters change.
- `allowBackup="true"` / `fullBackupOnly="false"` may be undesirable for sensitive apps.
- FileProvider authority/path misconfig causes URI permission failures.

**Study notes**
- Verify how Qt tooling populates `@APP_PERMISSIONS@`/`@APP_FEATURES@`.
- Trace `qtprovider_paths` generation to understand file-sharing scope.
- Confirm target API implications of `enableOnBackInvokedCallback` and large `configChanges` usage.

---

### `sources/desktop/qtbase/src/android/templates_cmake/app/build.gradle.in`

**Purpose**
- Template Gradle build script for Qt Android app modules generated from CMake.
- Defines Android plugin usage, SDK/NDK/tool versions, defaults, source sets, and deployment extras.

**Important symbols / configuration**
- Plugin alias: `libs.plugins.android.application` (version catalog driven).
- Template blocks:
  - `@GRADLE_DEPENDENCIES@`
  - `@DEFAULT_CONFIG_VALUES@`
  - `@SOURCE_SETS@`
  - `@ANDROID_DEPLOYMENT_EXTRAS@`
- SDK/toolchain pins:
  - `compileSdk` via `release(@ANDROID_COMPILE_SDK_RELEASE@)` + `minorApiLevel`
  - `buildToolsVersion`, `ndkVersion`
- App identity/version:
  - `applicationId`, `versionCode`, `versionName`
- Manifest placeholders passed to manifest:
  - `appName`, `appLibName`, `appArguments`
- Java settings:
  - Java 17 source/target compatibility
  - `-Xlint:all` for Java compile warnings
- Packaging detail:
  - `androidResources.noCompress += ['rcc']` to preserve Qt binary resource files.

**Dependencies**
- Android Gradle Plugin + Gradle version catalog (`libs` alias).
- Android SDK/Build Tools/NDK versions injected by Qt/CMake deployment.
- Java toolchain 17.

**Integration role**
- Build-time counterpart to `AndroidManifest.xml.in`; supplies placeholders and packaging config.
- Bridge layer where Qt deployment pipeline inserts generated dependencies, source sets, and extra Android blocks.

**Risks**
- Version placeholder mismatches (SDK/NDK/build tools) can fail sync/build.
- Java 17 requirement may break in environments with older JDK setup.
- `@ANDROID_DEPLOYMENT_EXTRAS@` can inject complex behavior; hard to reason without expansion.
- If `rcc` gets compressed, Qt resource loading can fail at runtime.

**Study notes**
- Inspect generated (post-substitution) `build.gradle` in an actual app to see concrete values.
- Correlate `@SOURCE_SETS@` with Qt-generated Java/Kotlin/native asset layout.
- Review where `libs.plugins.android.application` is defined (`libs.versions.toml`) to map AGP version constraints.

