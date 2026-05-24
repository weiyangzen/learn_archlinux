# Research: sources/desktop/qtbase/tests/auto/other/android/package_source_dir/custom_android_manifest_bundle/app/AndroidManifest.xml

Source group: `group-016424-03578f2a8021`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/desktop/qtbase/tests/auto/other/android/package_source_dir/custom_android_manifest_bundle/app/AndroidManifest.xml`

### Purpose
Custom Android manifest fixture for a QtBase Android test (`tst_package_source_dir_custom_android_manifest`). It validates that a user-supplied manifest bundle is packaged correctly and still wires required Qt Android runtime components.

### Important Symbols / Configuration
- `package="org.qtproject.example.tst_package_source_dir_custom_android_manifest"`
- App versioning: `versionCode="1"`, `versionName="1.0"`, `installLocation="auto"`.
- Permissions:
  - `android.permission.INTERNET`
  - `android.permission.WRITE_EXTERNAL_STORAGE`
- `<application>`:
  - `android:name="org.qtproject.qt.android.bindings.QtApplication"` (Qt runtime app class)
  - `android:hardwareAccelerated="true"`
  - `android:requestLegacyExternalStorage="true"`
  - Backup flags: `allowBackup="true"`, `fullBackupOnly="false"`
- `<activity>`:
  - `android:name="org.qtproject.qt.android.bindings.QtActivity"` (Qt entry activity)
  - Broad `configChanges` list to avoid activity recreation on many config changes
  - `launchMode="singleTop"`, `exported="true"`, `MAIN/LAUNCHER` intent filter
  - Qt metadata:
    - `android.app.lib_name="tst_package_source_dir_custom_android_manifest"`
    - `android.app.arguments=""`
- `<provider>`:
  - `androidx.core.content.FileProvider`
  - `authorities="${applicationId}.qtprovider"`
  - `@xml/qtprovider_paths` resource binding

### Dependencies
- Qt Android bindings:
  - `org.qtproject.qt.android.bindings.QtApplication`
  - `org.qtproject.qt.android.bindings.QtActivity`
- AndroidX Core `FileProvider`.
- Resource dependency: `res/xml/qtprovider_paths.xml` must exist.
- Gradle/applicationId substitution for `${applicationId}`.

### Integration Role
Acts as a controlled manifest input in Qt’s Android packaging tests under `package_source_dir/custom_android_manifest_bundle`, ensuring manifest overrides/customizations coexist with Qt-required metadata/activity wiring and provider setup.

### Risks / Compatibility Notes
- `WRITE_EXTERNAL_STORAGE` and `requestLegacyExternalStorage` are legacy/scoped-storage-sensitive; behavior differs on modern Android API levels.
- `android:exported="true"` is correct for launcher activity on newer Android, but accidental extra intent filters elsewhere could expand attack surface.
- FileProvider authority must remain unique and consistent with appId; mismatch breaks URI sharing.
- Missing `qtprovider_paths` resource would cause runtime/provider init failures.

### Study Notes
- Key Qt bootstrap hook is `android.app.lib_name`; wrong value can prevent native lib startup.
- This fixture is useful for understanding minimal Qt-on-Android manifest requirements plus custom manifest merge points.


