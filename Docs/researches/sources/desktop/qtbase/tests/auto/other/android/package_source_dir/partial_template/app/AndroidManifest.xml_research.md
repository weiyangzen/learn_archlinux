# Research: sources/desktop/qtbase/tests/auto/other/android/package_source_dir/partial_template/app/AndroidManifest.xml

Source group: `group-016425-f32a18486252`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/desktop/qtbase/tests/auto/other/android/package_source_dir/partial_template/app/AndroidManifest.xml`

### Purpose
Template Android manifest for a Qt Android test app (`tst_package_source_dir_partial_template`) under `package_source_dir/partial_template`. It defines runtime permissions, Qt entry points, launcher activity, and file-sharing provider wiring.

### Important symbols / configuration
- `package="org.qtproject.example.tst_package_source_dir_partial_template"`: static package name in this template file.
- App identity/version:
  - `android:versionCode="1"`, `android:versionName="1.0"`.
- Permissions:
  - `android.permission.INTERNET`
  - `android.permission.WRITE_EXTERNAL_STORAGE`
- `<application>`:
  - `android:name="org.qtproject.qt.android.bindings.QtApplication"` (Qt Android app class)
  - `android:label="${appName}"` (placeholder injected from Gradle manifest placeholders)
  - `android:requestLegacyExternalStorage="true"` (legacy storage behavior)
  - backup flags enabled (`allowBackup`, `fullBackupOnly`).
- Main `<activity>`:
  - `org.qtproject.qt.android.bindings.QtActivity`
  - broad `configChanges` handling (Qt keeps activity alive across many config changes)
  - launcher intent filter (`MAIN` + `LAUNCHER`)
  - Qt meta-data:
    - `android.app.lib_name = tst_package_source_dir_partial_template`
    - `android.app.arguments = ""`
- `FileProvider`:
  - `androidx.core.content.FileProvider`
  - authorities `${applicationId}.qtprovider`
  - paths resource `@xml/qtprovider_paths`.

### Dependencies
- Qt Android bindings classes (`QtApplication`, `QtActivity`).
- AndroidX Core `FileProvider`.
- Resource dependency on `xml/qtprovider_paths`.
- Requires Gradle placeholder resolution for `${appName}` and `${applicationId}`.

### Integration role
This manifest is part of a **partial template** test input. It exercises Android packaging/template substitution behavior in Qt’s test suite, especially interplay of static manifest fields plus injected placeholders.

### Risks / caveats
- `WRITE_EXTERNAL_STORAGE` and `requestLegacyExternalStorage` are legacy-sensitive on newer Android versions.
- Hardcoded `android.app.lib_name` must match produced native lib name.
- Placeholder mismatch (`appName`, `applicationId`) can break label/provider authorities.
- Large `configChanges` list may hide lifecycle/recreation issues (intentional for Qt, but noteworthy).

### Study notes
- Compare with generated final manifest in test outputs to verify placeholder and token expansion.
- Check how Qt test harness supplies `qtprovider_paths` and confirms provider authority uniqueness.
- Validate whether this template targets compatibility behavior rather than modern storage best practices.

---

## FILE: `sources/desktop/qtbase/tests/auto/other/android/package_source_dir/partial_template/app/build.gradle.in`

### Purpose
Parameterized Gradle build template (`.in`) for the same Qt Android partial-template test. It defines Android plugin/toolchain settings and insertion points for generated values.

### Important symbols / configuration
- Buildscript:
  - Repos: `google()`, `mavenCentral()`
  - AGP classpath: `com.android.tools.build:gradle:9.0.0`
- Plugin: `com.android.application`
- Template tokens (filled by Qt deployment tooling):
  - `@GRADLE_DEPENDENCIES@`
  - `@PACKAGE_NAME@`
  - `@ANDROID_COMPILE_SDK_VERSION@`
  - `@ANDROID_BUILD_TOOLS_VERSION@`
  - `@ANDROID_NDK_REVISION@`
  - `@DEFAULT_CONFIG_VALUES@`
  - `@SOURCE_SETS@`
  - `@ANDROID_DEPLOYMENT_EXTRAS@`
- `defaultConfig.manifestPlaceholders = [ appName:"tst_package_source_dir_partial_template_my" ]`
  - feeds `${appName}` used in `AndroidManifest.xml`.
- Java compatibility pinned to 17.
- `aaptOptions.noCompress 'rcc'` to preserve Qt resource container files.

### Dependencies
- Android Gradle Plugin and Gradle runtime compatibility requirements (implicit).
- NDK version supplied externally via token.
- Dependencies and source sets are injected by Qt packaging/deployment generation.

### Integration role
Acts as the build-side counterpart to the manifest template. It bridges Qt-generated deployment metadata into Android build config and manifest placeholders, enabling test coverage of partial template substitution and packaging behavior.

### Risks / caveats
- AGP `9.0.0` requires matching Gradle/JDK ecosystem; version drift can break builds.
- Token replacement failures leave invalid Gradle syntax.
- Manifest placeholders must stay consistent with manifest usage.
- `aaptOptions` syntax may evolve across AGP versions; test stability depends on toolchain expectations.

### Study notes
- Track where each `@...@` token is produced in Qt deploy tooling to understand failure points.
- Verify final rendered `build.gradle` during test runs for complete token expansion.
- Confirm Java 17 and AGP 9 constraints align with CI/toolchain matrix for this test.

